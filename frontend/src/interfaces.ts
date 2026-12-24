export interface BookLookup {
  id: number;
  google_volume_id: string;
  isbn13: string | null;
  isbn10: string | null;
  title: string;
  subtitle: string | null;
  authors: string[];
  publisher: string | null;
  published_date: string | null;
  description: string | null;
  page_count: number | null;
  language: string | null;
  categories: string[];
  cover_url: string | null;
  preview_url: string | null;
  source: string;
  owned: boolean;
}

const API_URL = "http://localhost:8000";

export async function lookupBook(
  isbn: string
): Promise<BookLookup> {
  const response = await fetch(
    `${API_URL}/lookup/${encodeURIComponent(isbn)}`
  );

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail ?? "Book lookup failed");
  }

  return response.json();
}