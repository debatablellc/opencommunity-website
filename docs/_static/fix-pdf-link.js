(function () {
    var links = document.querySelectorAll('a[href="OpenCommunity-Documentation.pdf"]');
    if (!links.length) return;
    var brand = document.querySelector('a.sidebar-brand');
    var brandHref = (brand && brand.getAttribute('href') !== '#')
        ? brand.getAttribute('href')
        : 'index.html';
    var root = new URL(brandHref, location.href).href.replace(/[^/]*$/, '');
    links.forEach(function (a) { a.href = root + 'OpenCommunity-Documentation.pdf'; });
})();
