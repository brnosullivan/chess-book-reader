# Chess Book Reader

Open a chess book PDF and study it interactively:

- **Click a diagram** to load the position onto a Lichess-style board (chessground).
- **Click a move in the text** to play the line up to it, including side variations and exercise solutions.
- Step through lines with the arrow keys, play your own (legal) moves, and branch off.
- **Engine**: Stockfish 19 (lite, WASM) runs in your browser, offline. Or open the position on Lichess.
- Your PDFs never leave your computer: they are read in the browser and nothing is uploaded.

Supported diagram fonts so far: New In Chess books, and LaTeX `skak` books (e.g. Polgár's *Chess: 5334 Problems*).
Add more in `FONT_MAPS` in `src/app.html`.

## Use it

Open the hosted page, or download `index.html` and open it in Chrome. It is a single self-contained file.

## Build

`src/app.html` is the source. `src/mk.sh` inlines pdf.js 3.11.174 (legacy build), chessground 9.2.1, chess.js 1.4 and
Stockfish 19 lite (bundled with esbuild `--target=es2017` from the `src/*-entry.js` files) into one `index.html`.
Adjust the paths in `mk.sh` to where those packages are installed.

## Licence

GPL-3.0 (the bundled chessground and Stockfish are GPL-3.0). pdf.js is Apache-2.0, chess.js is BSD-2-Clause.
