import sys, base64
src, pdfjs, worker, cgjs, chessjs, sfjs, sfwasm, out, *css = sys.argv[1:]
r = lambda f: open(f, encoding='utf-8').read()
h = r(src)
h = h.replace('<style>/*CGCSS*/</style>', '<style>' + '\n'.join(r(c) for c in css) + '</style>', 1)
h = h.replace('<script>/*CGJS*/</script>', '<script>' + r(cgjs) + '</script>', 1)
h = h.replace('<script>/*CHESSJS*/</script>', '<script>' + r(chessjs) + '</script>', 1)
h = h.replace('/*SFWASM*/', base64.b64encode(open(sfwasm, 'rb').read()).decode(), 1)
h = h.replace('/*SFJS*/', r(sfjs), 1)
h = h.replace('<script>/*PDFJS*/</script>', '<script>' + r(pdfjs) + '</script>', 1)
h = h.replace('/*PDFWORKER*/', r(worker), 1)
open(out, 'w', encoding='utf-8').write(h)
