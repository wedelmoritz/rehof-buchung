"""Rechnungs-PDF (WeasyPrint).

Bewusst zweigeteilt:
  * `invoice_html` baut nur die HTML-Zeichenkette (reines Django-Templating,
    ohne native Abhängigkeiten – damit gut testbar) und
  * `invoice_pdf_bytes` rendert daraus mit WeasyPrint ein PDF.

WeasyPrint braucht native Bibliotheken (Pango/Cairo), die im Docker-Image
installiert sind. In einer Umgebung ohne diese Libs schlägt erst der Aufruf von
`invoice_pdf_bytes` fehl, nicht schon der Import dieses Moduls – `weasyprint`
wird daher absichtlich erst zur Laufzeit importiert.
"""
from __future__ import annotations

from django.template.loader import render_to_string

from .models import Invoice, ShopConfig


def invoice_context(invoice: Invoice) -> dict:
    cfg = ShopConfig.get_solo()
    return {
        "invoice": invoice,
        "purchase_groups": invoice.purchase_groups(),
        "breakdown": invoice.vat_breakdown(),
        "payment_term_days": cfg.payment_term_days,
    }


def invoice_html(invoice: Invoice) -> str:
    """Eigenständiges Druck-HTML der Rechnung (ohne base.html)."""
    return render_to_string("shop/invoice_pdf.html", invoice_context(invoice))


def weasyprint_available() -> bool:
    try:
        import weasyprint  # noqa: F401
        return True
    except Exception:
        return False


def _no_remote_fetcher(url, *args, **kwargs):
    """URL-Fetcher für WeasyPrint, der KEINE Netz-/Datei-Abrufe zulässt (nur
    `data:`-URIs). Das Rechnungs-PDF referenziert ohnehin keine externen
    Ressourcen; so kann selbst eingeschleuster Inhalt WeasyPrint nicht zu einem
    Abruf interner URLs verleiten (SSRF-Schutz, ADR 0061)."""
    if not url.startswith("data:"):
        raise ValueError(f"Externer Ressourcen-Abruf im PDF blockiert: {url}")
    try:
        from weasyprint.urls import URLFetcher  # noqa: F401  (WeasyPrint ≥ 68)
    except ImportError:                             # ältere Versionen
        from weasyprint.urls import default_url_fetcher
        return default_url_fetcher(url, *args, **kwargs)
    return safe_url_fetcher().fetch(url)


def safe_url_fetcher():
    """Versionsfester Fetcher für ``HTML(url_fetcher=…)``, der nur ``data:``
    erlaubt. Ab WeasyPrint 70 muss das ein ``URLFetcher``-Objekt sein (eine
    reine Funktion bricht dort, ``default_url_fetcher`` gibt es nicht mehr);
    vor 68 gibt es die Klasse nicht → Rückfall auf die Funktion."""
    try:
        from weasyprint.urls import URLFetcher
    except ImportError:
        return _no_remote_fetcher
    return URLFetcher(allowed_protocols={"data"}, allow_redirects=False)


def invoice_pdf_bytes(invoice: Invoice) -> bytes:
    """Rendert die Rechnung als PDF. Wirft, wenn WeasyPrint/native Libs fehlen."""
    from weasyprint import HTML
    return HTML(string=invoice_html(invoice),
                url_fetcher=safe_url_fetcher()).write_pdf()
