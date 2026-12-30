import { useState, useEffect } from 'react'
import Sidebar from './Sidebar'
import Header from './Header'
import './AppLayout.css'

function AppLayout({ title, children }) {
  const [theme, setTheme] = useState('light')

  useEffect(() => {
    document.documentElement.dataset.theme = theme
  }, [theme])

  function handleToggleTheme() {
    setTheme((previousTheme) =>
      previousTheme === 'light' ? 'dark' : 'light'
    )
  }

  return (
    <div className="app-layout">
      <Sidebar />

      <div className="app-body">
        <Header
          title={title}
          theme={theme}
          onToggleTheme={handleToggleTheme}
        />

        <main className="app-content">
          {children}
        </main>
      </div>
    </div>
  )
}

export default AppLayout
