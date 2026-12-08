import "@testing-library/jest-dom/vitest";
import { vi } from "vitest";

// Node can expose its own localStorage global alongside the jsdom document.
const entries = new Map<string, string>();
vi.stubGlobal("localStorage", {
  getItem: (key: string) => entries.get(key) ?? null,
  setItem: (key: string, value: string) => entries.set(key, value),
  removeItem: (key: string) => entries.delete(key),
  clear: () => entries.clear(),
});
