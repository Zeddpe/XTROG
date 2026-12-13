import re
import threading
import tkinter as tk
from html import unescape
from html.parser import HTMLParser
from tkinter import ttk, messagebox
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen


APP_BG = "#10131a"
PANEL_BG = "#191f2b"
TEXT = "#f2f4f8"
MUTED = "#9aa4b2"
ACCENT = "#8b7cff"
SUCCESS = "#46c78e"
DEFAULT_URL = "https://animesonlinecc.to/anime/hotaru-no-yomeiri/"
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Safari/537.36"
)


class PageParser(HTMLParser):
    """Extrai links de episodios, preservando a temporada em que aparecem."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.anchors = []
        self.players = []
        self._anchor = None
        self.current_season = 1
        self._recent_text = ""

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag.lower() == "a":
            self._anchor = {"href": attrs.get("href", ""), "text": "", "season": self.current_season}
        if tag.lower() in ("iframe", "embed", "source"):
            for key in ("src", "data-src", "data-lazy-src"):
                value = attrs.get(key)
                if value:
                    self.players.append(value)
        for key in ("src", "data-src", "data-lazy-src"):
            value = attrs.get(key, "")
            if value and "blogger.com/video.g" in value:
                self.players.append(value)

    def handle_data(self, data):
        self._recent_text = (self._recent_text + " " + data)[-160:]
        season_match = re.search(
            r"(?:temporada\s*(\d+)|(\d+)\s*temporada)",
            self._recent_text,
            flags=re.IGNORECASE,
        )
        if season_match:
            self.current_season = int(season_match.group(1) or season_match.group(2))
        if self._anchor is not None:
            self._anchor["text"] += data
            self._anchor["season"] = self.current_season

    def handle_endtag(self, tag):
        if tag.lower() == "a" and self._anchor is not None:
            self.anchors.append(self._anchor)
            self._anchor = None

def download_page(url):
    request = Request(url, headers={"User-Agent": USER_AGENT})
    with urlopen(request, timeout=25) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(charset, errors="replace")


def clean_url(value, base_url):
    value = unescape(value.strip()).replace("\/", "/")
    if value.startswith("//"):
        value = "https:" + value
    return urljoin(base_url, value)


def is_blogger_player(url):
    parsed = urlparse(url)
    return (
        parsed.hostname in ("blogger.com", "www.blogger.com")
        and parsed.path.rstrip("/") == "/video.g"
        and bool(parsed.query)
    )


def find_blogger_links(html, base_url):
    parser = PageParser()
    parser.feed(html)
    candidates = list(parser.players)

    # Alguns temas deixam a URL do player diretamente no HTML ou em atributos.
    pattern = r"""(?:https?:)?//(?:www\.)?blogger\.com/video\.g\?[^\"'<>\s]+"""
    candidates.extend(re.findall(pattern, html, flags=re.IGNORECASE))

    found = []
    for candidate in candidates:
        candidate = clean_url(candidate, base_url).rstrip("),;")
        if is_blogger_player(candidate) and candidate not in found:
            found.append(candidate)
    return found


def episode_number(text, href):
    combined = unescape(text or "") + " " + unescape(href or "")
    patterns = (
        r"epis[oó]dio\s*[-:#]?\s*(\d+)",
        r"ep\s*[-:#]?\s*(\d+)",
        r"episode\s*[-:#]?\s*(\d+)",
    )
    for pattern in patterns:
        match = re.search(pattern, combined, flags=re.IGNORECASE)
        if match:
            return int(match.group(1))
    return None


def extract_episode_pages(anime_url, html):
    parser = PageParser()
    parser.feed(html)
    episodes = []
    seen = set()
    for item in parser.anchors:
        href = (item.get("href") or "").strip()
        number = episode_number(item.get("text", ""), href)
        if not href or number is None:
            continue
        full_url = clean_url(href, anime_url)
        parsed = urlparse(full_url)
        if parsed.scheme not in ("http", "https"):
            continue
        if parsed.hostname and parsed.hostname.endswith("animesonlinecc.to"):
            season = int(item.get("season") or 1)
            identity = (season, number, full_url)
            if identity not in seen:
                seen.add(identity)
                episodes.append(identity)
    return sorted(episodes, key=lambda item: (item[0], item[1], item[2]))

def scan_anime(anime_url, progress_callback):
    parsed = urlparse(anime_url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError("Cole um endereço HTTP ou HTTPS válido.")
    progress_callback("Abrindo a página do anime...")
    anime_html = download_page(anime_url)
    episodes = extract_episode_pages(anime_url, anime_html)
    if not episodes:
        raise RuntimeError(
            "Não encontrei episódios nessa página. O site pode ter mudado "
            "a estrutura ou bloqueado a leitura automática."
        )
    results = []
    total = len(episodes)
    for index, (season, number, episode_url) in enumerate(episodes, start=1):
        progress_callback(f"Analisando temporada {season}, episódio {number} ({index}/{total})...")
        try:
            episode_html = download_page(episode_url)
            blogger_links = find_blogger_links(episode_html, episode_url)
            for link in blogger_links:
                results.append({"season": season, "number": number, "episode_url": episode_url, "blogger_url": link})
        except Exception as exc:
            results.append({"season": season, "number": number, "episode_url": episode_url, "blogger_url": "", "error": str(exc)})
    return episodes, results

class XTROGApp:
    def __init__(self, root):
        self.root = root
        self.root.title("XTROG")
        self.root.geometry("980x680")
        self.root.minsize(720, 520)
        self.root.configure(bg=APP_BG)
        self.results = []
        self.busy = False

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "XTROG.Treeview",
            background=PANEL_BG,
            foreground=TEXT,
            fieldbackground=PANEL_BG,
            rowheight=34,
            borderwidth=0,
            font=("Segoe UI", 10),
        )
        style.configure(
            "XTROG.Treeview.Heading",
            background="#252d3b",
            foreground=TEXT,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
        )
        style.map("XTROG.Treeview", background=[("selected", "#39345f")])

        self.build_interface()

    def build_interface(self):
        outer = tk.Frame(self.root, bg=APP_BG, padx=28, pady=24)
        outer.pack(fill="both", expand=True)

        tk.Label(
            outer, text="XTROG", bg=APP_BG, fg=TEXT,
            font=("Segoe UI", 27, "bold")
        ).pack(anchor="w")
        tk.Label(
            outer,
            text="ANIME EXTRACTOR  •  LOCALIZADOR DE LINKS DE EPISÓDIOS",
            bg=APP_BG, fg=MUTED, font=("Segoe UI", 9, "bold")
        ).pack(anchor="w", pady=(0, 22))

        tk.Label(
            outer, text="Endereço da página do anime",
            bg=APP_BG, fg=TEXT, font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(0, 8))

        input_row = tk.Frame(outer, bg=APP_BG)
        input_row.pack(fill="x")
        self.url_entry = tk.Entry(
            input_row, bg=PANEL_BG, fg=TEXT, insertbackground=TEXT,
            relief="flat", font=("Segoe UI", 11), bd=0
        )
        self.url_entry.pack(side="left", fill="x", expand=True, ipady=13, padx=(0, 10))
        self.url_entry.insert(0, DEFAULT_URL)

        self.scan_button = tk.Button(
            input_row, text="Analisar anime", command=self.start_scan,
            bg=ACCENT, fg="white", activebackground="#7566e8",
            activeforeground="white", relief="flat", bd=0,
            font=("Segoe UI", 10, "bold"), padx=18, pady=12,
            cursor="hand2"
        )
        self.scan_button.pack(side="right")

        status_panel = tk.Frame(outer, bg=PANEL_BG, padx=14, pady=11)
        status_panel.pack(fill="x", pady=18)
        self.status_label = tk.Label(
            status_panel, text="Cole o link de um anime e clique em Analisar anime.",
            bg=PANEL_BG, fg=MUTED, font=("Segoe UI", 9), anchor="w"
        )
        self.status_label.pack(fill="x")

        table_frame = tk.Frame(outer, bg=APP_BG)
        table_frame.pack(fill="both", expand=True)
        columns = ("episode", "status", "link")
        self.table = ttk.Treeview(
            table_frame, columns=columns, show="headings",
            style="XTROG.Treeview", selectmode="browse"
        )
        self.table.heading("episode", text="TEMPORADA / EPISÓDIO")
        self.table.heading("status", text="RESULTADO")
        self.table.heading("link", text="LINK DO BLOGGER")
        self.table.column("episode", width=170, anchor="center", stretch=False)
        self.table.column("status", width=150, anchor="center", stretch=False)
        self.table.column("link", width=560, anchor="w")
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        footer = tk.Frame(outer, bg=APP_BG)
        footer.pack(fill="x", pady=(16, 0))
        self.copy_button = tk.Button(
            footer, text="Copiar todos os links", command=self.copy_all,
            bg="#252d3b", fg=TEXT, activebackground="#343e50",
            activeforeground=TEXT, relief="flat", bd=0,
            font=("Segoe UI", 9, "bold"), padx=15, pady=10,
            cursor="hand2", state="disabled"
        )
        self.copy_button.pack(side="left")
        self.count_label = tk.Label(
            footer, text="0 episódios", bg=APP_BG, fg=MUTED,
            font=("Segoe UI", 9)
        )
        self.count_label.pack(side="right")

        tk.Label(
            outer,
            text="O XTROG organiza links públicos de players incorporados. "
                 "A disponibilidade depende do site de origem.",
            bg=APP_BG, fg="#6f7a89", font=("Segoe UI", 8)
        ).pack(anchor="w", pady=(13, 0))

    def set_status(self, message):
        self.status_label.config(text=message)

    def start_scan(self):
        if self.busy:
            return
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showwarning("XTROG", "Cole o endereço da página do anime.")
            return

        self.busy = True
        self.scan_button.config(state="disabled", text="Analisando...")
        self.copy_button.config(state="disabled")
        self.results = []
        for item in self.table.get_children():
            self.table.delete(item)
        self.count_label.config(text="Analisando...")
        self.set_status("Iniciando análise...")
        threading.Thread(target=self.scan_worker, args=(url,), daemon=True).start()

    def scan_worker(self, url):
        try:
            episodes, results = scan_anime(
                url, lambda message: self.root.after(0, self.set_status, message)
            )
            self.root.after(0, self.show_results, episodes, results)
        except Exception as exc:
            self.root.after(0, self.scan_failed, str(exc))

    def show_results(self, episodes, results):
        self.busy = False
        self.scan_button.config(state="normal", text="Analisar anime")
        self.results = results
        by_episode = {}
        for item in results:
            key = (item["season"], item["number"], item["episode_url"])
            by_episode.setdefault(key, []).append(item)
        for season, number, episode_url in episodes:
            found = by_episode.get((season, number, episode_url), [])
            label = f"T{season:02d} • Ep. {number:02d}"
            if found and any(item["blogger_url"] for item in found):
                for item in found:
                    if item["blogger_url"]:
                        self.table.insert("", "end", values=(label, "Link encontrado", item["blogger_url"]))
            elif found:
                error = found[0].get("error", "Player Blogger não encontrado")
                self.table.insert("", "end", values=(label, "Não localizado", error))
            else:
                self.table.insert("", "end", values=(label, "Não localizado", "Player Blogger não encontrado"))
        found_count = sum(1 for item in results if item["blogger_url"])
        season_count = len({season for season, _, _ in episodes})
        self.count_label.config(text=f"{season_count} temporadas • {len(episodes)} episódios • {found_count} links")
        self.copy_button.config(state="normal" if found_count else "disabled")
        if found_count:
            self.set_status("Análise concluída. Temporadas e episódios organizados separadamente.")
        else:
            self.set_status("Os episódios foram encontrados, mas nenhum link Blogger foi identificado. O site pode carregar o player dinamicamente.")
    def scan_failed(self, message):
        self.busy = False
        self.scan_button.config(state="normal", text="Analisar anime")
        self.count_label.config(text="Falha na análise")
        self.set_status(message)
        messagebox.showerror("Não foi possível analisar", message)

    def copy_all(self):
        links = [
            f"Temporada {item['season']} - Episódio {item['number']}: {item['blogger_url']}"
            for item in self.results if item.get("blogger_url")
        ]
        if not links:
            return
        self.root.clipboard_clear()
        self.root.clipboard_append("\n".join(links))
        self.set_status(f"{len(links)} link(s) copiado(s) para a área de transferência.")


def main():
    root = tk.Tk()
    XTROGApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
