# src/utils/html.py

import html # Python's built-in HTML escaping module

def escape(text: str) -> str:
    """
    Escapes HTML special characters in text (e.g., < to &lt;, > to &gt;, & to &amp;).
    This is crucial when you have parse_mode='HTML' enabled and want to display
    user-provided text safely without it being interpreted as HTML tags.
    """
    if not isinstance(text, str):
        return ""
    return html.escape(text)

def bold(text: str) -> str:
    """Wraps text in <b> tags for HTML formatting."""
    return f"<b>{text}</b>"


def italic(text: str) -> str:
    """Wraps text in <i> tags for HTML formatting."""
    return f"<i>{text}</i>"


def underline(text: str) -> str:
    """Wraps text in <u> tags for HTML formatting."""
    return f"<u>{text}</u>"


def strikethrough(text: str) -> str:
    """Wraps text in <s> tags for HTML formatting."""
    return f"<s>{text}</s>"


def code(text: str) -> str:
    """Wraps text in <code> tags for inline code."""
    return f"<code>{text}</code>"


def pre(text: str) -> str:
    """Wraps text in <pre> tags for preformatted code blocks."""
    return f"<pre>{text}</pre>"


def quote(text: str) -> str:
    """Wraps text in <blockquote> tags for quoted text."""
    return f"<blockquote>{text}</blockquote>"


def link(text: str, url: str) -> str:
    """Creates a clickable hyperlink."""
    return f'<a href="{url}">{text}</a>'


def spoiler(text: str) -> str:
    """Hides text behind a spoiler tag (Telegram feature)."""
    return f"<spoiler>{text}</spoiler>"