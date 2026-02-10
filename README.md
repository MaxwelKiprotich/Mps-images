# Using candidates-with-images.json from the frontend

The dataset at [data/candidates-with-images.json](data/candidates-with-images.json) already includes image paths for MPs, Governors, and parties, so the frontend only needs to fetch this JSON and render.

## Data shape (per candidate)
```json
{
  "code": "001",
  "county": "Mombasa",
  "name": "Abdullswamad Nassir",
  "party": "ODM",
  "position": "Governor",
  "constituency": null,
  "term": "2022-2027",
  "mp_image": null,
  "governor_image": "governors/Abdul Shariff Nassir - Mombasa Governor.jpg",
  "party_image": "parties/orange democratic movement.jpg"
}
```

## Serving the assets
- Keep folders as-is: `data/`, `mps/`, `governors/`, `parties/`.
- Serve the repo root as the web root so paths resolve (e.g., `/mps/Fafi – Farah Salah Yakub (UDA).jpg`).
- Local dev examples: `npx serve .` or `python -m http.server 8000`, then fetch `/data/candidates-with-images.json`.

## Fetching in React
```javascript
import { useEffect, useState } from "react";

export default function Candidates() {
  const [rows, setRows] = useState([]);

  useEffect(() => {
    fetch("/data/candidates-with-images.json")
      .then((res) => res.json())
      .then((data) => setRows(data.candidates))
      .catch(console.error);
  }, []);

  const pickImage = (c) => c.governor_image || c.mp_image || c.party_image;

  return (
    <div>
      {rows.map((c) => (
        <article key={`${c.county}-${c.name}`}>
          <h3>{c.name} — {c.position}</h3>
          {pickImage(c) && <img src={`/${pickImage(c)}`} alt={c.name} width={180} />}
          <p>{c.county}{c.constituency ? ` — ${c.constituency}` : ""}</p>
          <p>{c.party} · {c.term}</p>
        </article>
      ))}
    </div>
  );
}
```

## Fetching in plain JS
```html
<script>
fetch('/data/candidates-with-images.json')
  .then(r => r.json())
  .then(data => {
    const list = document.getElementById('list');
    data.candidates.forEach(c => {
      const card = document.createElement('div');
      card.innerHTML = `<h3>${c.name} — ${c.position}</h3>`;
      const img = c.governor_image || c.mp_image || c.party_image;
      if (img) card.innerHTML += `<img src="/${img}" width="180" />`;
      card.innerHTML += `<p>${c.county}${c.constituency ? ' — ' + c.constituency : ''}</p>`;
      card.innerHTML += `<p>${c.party} · ${c.term}</p>`;
      list.appendChild(card);
    });
  });
</script>
<div id="list"></div>
```

## Notes
- Image paths are relative; prefix with `/` when served from the repo root.
- Missing images are `null`; guard before rendering `<img>`.
- After adding photos, rerun `powershell -ExecutionPolicy Bypass -File match_candidates_images.ps1` to refresh the JSON.
