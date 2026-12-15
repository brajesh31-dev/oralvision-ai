import { useEffect } from "react";

const SITE = import.meta.env.VITE_SITE_URL?.replace(/\/$/, "") || window.location.origin;

/** Per-route title, description and canonical URL for crawlers and link previews. */
export function useSeo(title: string, description?: string, opts: { noindex?: boolean } = {}) {
  useEffect(() => {
    document.title = title.includes("OralVision AI") ? title : `${title} | OralVision AI`;
    const set = (tag: "meta" | "link", key: "name" | "property" | "rel", name: string,
      attr: "content" | "href", value: string) => {
      let el = document.head.querySelector<HTMLElement>(`${tag}[${key}="${CSS.escape(name)}"]`);
      if (!el) {
        el = document.createElement(tag);
        el.setAttribute(key, name);
        document.head.appendChild(el);
      }
      el.setAttribute(attr, value);
    };
    if (description) {
      set("meta", "name", "description", "content", description);
      set("meta", "property", "og:description", "content", description);
    }
    set("meta", "property", "og:title", "content", document.title);
    set("link", "rel", "canonical", "href", SITE + window.location.pathname);
    set("meta", "property", "og:url", "content", SITE + window.location.pathname);
    set("meta", "name", "robots", "content", opts.noindex ? "noindex, nofollow" : "index, follow");
  }, [title, description, opts.noindex]);
}
