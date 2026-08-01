import LedgerReveal from '../components/LedgerReveal.jsx'
import './Login.css'

// The backend URL. In Step 3 we'll move this to an environment variable
// (VITE_API_URL) so it's easy to point at a deployed backend later —
// hardcoded for now since we only have localhost to worry about.
const API_URL = 'http://localhost:8000'

export default function Login() {
  function handleGithubLogin() {
    // This is a full browser redirect, NOT a fetch() call. OAuth login
    // has to happen as a real page navigation — GitHub needs to show
    // its own consent screen, which can't happen inside a background
    // API request.
    window.location.href = `${API_URL}/auth/github/login`
  }

  return (
    <div className="login">
      <section className="login__hero">
        <p className="login__eyebrow">Changelog Whisperer</p>
        <h1 className="login__headline">
          Every commit
          <br />
          has a story.
        </h1>
        <p className="login__subhead">
          Connect a repo, pick a date range, and get release notes a human
          would actually want to read.
        </p>
        <LedgerReveal />
      </section>

      <section className="login__panel">
        <div className="login__card">
          <h2 className="login__card-title">Sign in</h2>
          <p className="login__card-copy">
            We use your GitHub account for both login and repo access — no
            separate password to create.
          </p>
          <button className="login__github-button" onClick={handleGithubLogin}>
            <GithubMark />
            Continue with GitHub
          </button>
        </div>
      </section>
    </div>
  )
}

function GithubMark() {
  return (
    <svg width="18" height="18" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true">
      <path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8z" />
    </svg>
  )
}