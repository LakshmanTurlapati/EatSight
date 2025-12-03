export const storageService = {
  setItem(key: string, value: string): void {
    localStorage.setItem(key, value);
  },

  getItem(key: string): string | null {
    return localStorage.getItem(key);
  },

  removeItem(key: string): void {
    localStorage.removeItem(key);
  },

  clear(): void {
    localStorage.clear();
  },

  setJSON(key: string, value: any): void {
    localStorage.setItem(key, JSON.stringify(value));
  },

  getJSON(key: string): any {
    const value = localStorage.getItem(key);
    return value ? JSON.parse(value) : null;
  },
};
