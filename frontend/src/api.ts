const API_URL = import.meta.env.VITE_API_URL

export async function fetchBook(value: string){
    const response = await fetch(
        `${API_URL}/lookup/${encodeURIComponent(value)}`
    );

    const data = await response.json();

    console.log(data)

    if (!response.ok) {
        throw new Error(data.detail || "Book not found");
    }
    return data;
}

export async function addToCollection(isbn13: string){
    const response = await fetch(
        `${API_URL}/users/isbn/${isbn13}`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({user_id: 1})
        });
    return response.status
}

export async function removeFromCollection(isbn13: string){
    const response = await fetch(
        `${API_URL}/users/isbn/${isbn13}`, {
            method: "DELETE",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({user_id: 1})
        });
    return response.status
}

export async function getCollection(){
    const response = await fetch(
        `${API_URL}/user/collection`, {
            method: "POST",
            headers: {
                "Content-type": "application/json",
            },
            body: JSON.stringify({user_id: 1})
        });
    return response.json()
}

export async function getAllBooks(){
    const response = await fetch(
        `${API_URL}/books`, {
            method: "GET"
        }
    )
    return response.json()
}