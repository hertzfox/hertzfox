const PAGE = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hertzfox · Back soon</title>
<style>
  body {
    margin: 0;
    min-height: 100vh;
    display: grid;
    place-items: center;
    background: #F6F5F2;
    color: #17181C;
    font-family: Inter, system-ui, sans-serif;
    text-align: center;
  }
  h1 {
    margin: 0 0 1rem;
    color: #008080;
    font-weight: 600;
    letter-spacing: 0.12em;
  }
  @media (prefers-color-scheme: dark) {
    body { background: #17181C; color: #F6F5F2; }
    h1 { color: #00A3A3; }
  }
</style>
</head>
<body>
<main>
<h1>HERTZFOX</h1>
<p>Back soon. The site is offline for a moment.</p>
</main>
</body>
</html>`;

export default {
  async fetch(request) {
    try {
      const response = await fetch(request);
      if (response.status !== 502 && response.status !== 504 && response.status < 520) {
        return response;
      }
      response.body?.cancel();
    } catch {}
    return new Response(PAGE, {
      status: 503,
      headers: {
        'content-type': 'text/html; charset=utf-8',
        'cache-control': 'no-store',
        'retry-after': '300',
      },
    });
  },
};