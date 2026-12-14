// 301 every www.fowdar.dev request to the same path on fowdar.dev.
// Runs only on the www.fowdar.dev/* route, so the main site stays plain static Pages.
export default {
  fetch(request) {
    const url = new URL(request.url);
    url.hostname = 'fowdar.dev';
    url.protocol = 'https:';
    return Response.redirect(url.toString(), 301);
  },
};
