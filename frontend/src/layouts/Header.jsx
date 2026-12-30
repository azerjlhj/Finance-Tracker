import { Moon, Sun } from 'lucide-react'
import './Header.css'

function Header({ title, theme, onToggleTheme }) {
  const isDark = theme === 'dark'

  return (
    <header className="app-header">
      <h1 className="header-title">{title}</h1>

      <button
        type="button"
        className="theme-toggle"
        onClick={onToggleTheme}
        aria-label={isDark ? 'Switch to light mode' : 'Switch to dark mode'}
      >
        {isDark ? (
          <Sun size={20} aria-hidden="true" />
        ) : (
          <Moon size={20} aria-hidden="true" />
        )}
      </button>
    </header>
  )
}

export default Header
