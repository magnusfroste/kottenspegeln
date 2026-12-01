# Kotten och spegeln

Statisk webbapp (åk 1–4, matematik): symmetri. Den vänstra halvan av en bild är
fylld med färgade nötter; barnet väljer bland tre halvor den som gör hela bilden
spegelvänd runt mittlinjen. Felvalen är en förskjutning, en vändning eller en
vridning. Tränar MA.1-3.3.5 (symmetri) och MA.1-3.3.1 (lägesord).

Inga beroenden, inga konton, ingen spårning utöver skolappar-kodsnutten.

- `public/` – hela appen (serveras av nginx i containern)
- `verify.mjs` – maskinell kontroll av uppgiftsgeneratorn (`node verify.mjs`)
- `kit.py` – ritar ikoner, favicon och og-bild

## Play it

**https://kottenspegeln.skolappar.org/** – free, no account, works on a tablet, a phone and a computer.
In the catalogue: https://www.skolappar.org/app/abd761b0-fa64-46a6-a00a-08616b456a9e

> Vilken halva är spegelvänd?

## About Skolappar

[Skolappar](https://www.skolappar.org) (formerly skolappar.com) is a free catalogue of learning apps for
children, made by parents who build apps for their own children with their AI agents. The apps are open
source: free to play, free to share and free to build on.

## Build your own

Connect your AI agent (Claude, ChatGPT, Hermes, Cursor …) to **`https://www.skolappar.org/mcp`**. It gets the
build guide, ready-made starters, Kotten the mascot and the checks, and it submits the finished app for review.

Publish the app wherever you like:

- **[Shipholm](https://shipholm.com)** is made for it – your agent publishes in one step, a push to `main` is
  the deploy, it runs in Europe and small apps are free. It also gives the app recorded Swedish voices,
  pictures in Skolappar's style and AI of its own.
- **Vercel, Netlify** or any other web host works just as well – Skolappar only needs a public https address.

## License

MIT – free to use, share and change. See [LICENSE](LICENSE).
