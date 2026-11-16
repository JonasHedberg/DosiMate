/* No analytics, network requests or cookies. We derive the repository owner only on GitHub Pages. */
(function () {
  'use strict';
  var repo = 'DosiMate';
  var hostname = window.location.hostname || '';
  var owner = '';
  var githubPage = hostname.match(/^([a-zA-Z0-9-]+)\.github\.io$/i);
  if (githubPage) owner = githubPage[1];
  // For a custom domain or local preview, set this to the REAL repository owner.
  // Leave empty for https://OWNER.github.io/DosiMate/ (automatic resolution).
  var configuredOwner = '';
  if (configuredOwner) owner = configuredOwner;
  var repositoryURL = owner ? 'https://github.com/' + encodeURIComponent(owner) + '/' + repo : '';
  document.querySelectorAll('[data-github-repository]').forEach(function (el) {
    el.href = repositoryURL || 'https://github.com/search?q=DosiMate&type=repositories';
    if (!repositoryURL) el.title = el.dataset.fallbackTitle || 'Find the repository DosiMate on GitHub';
  });
  document.querySelectorAll('[data-github-issues]').forEach(function (el) {
    el.href = repositoryURL ? repositoryURL + '/issues' : 'https://github.com/search?q=DosiMate&type=repositories';
    if (!repositoryURL) el.title = el.dataset.fallbackTitle || 'Find DosiMate on GitHub and open Issues';
  });
  document.querySelectorAll('[data-github-new-issue]').forEach(function (el) {
    el.href = repositoryURL ? repositoryURL + '/issues/new' : 'https://github.com/search?q=DosiMate&type=repositories';
    if (!repositoryURL) el.title = el.dataset.fallbackTitle || 'Find DosiMate on GitHub and open Issues';
  });
  document.querySelectorAll('[data-repo-url]').forEach(function (el) {
    if (repositoryURL) el.textContent = repositoryURL + '/issues';
  });
})();
