import {
  Wallet,
  LayoutDashboard,
  ArrowLeftRight,
  Tags,
} from 'lucide-react'
import './Sidebar.css'

const navigationItems = [
  {
    label: 'Dashboard',
    path: '/',
    icon: LayoutDashboard,
  },
  {
    label: 'Transactions',
    path: '/transactions',
    icon: ArrowLeftRight,
  },
  {
    label: 'Categories',
    path: '/categories',
    icon: Tags,
  },
]

function Sidebar() {
  return (
    <aside className="sidebar">
      <div className="sidebar-brand">
        <Wallet size={28} />
        <span>Finance Tracker</span>
      </div>

      <nav className="sidebar-navigation" aria-label="Main navigation">
        <p className="sidebar-section-label">Navigation</p>

        <ul className="sidebar-navigation-list">
          {navigationItems.map(({ label, path, icon: Icon }) => (
            <li key={path}>
              <a href={path} className="sidebar-link">
                <Icon size={20} aria-hidden="true" />
                <span>{label}</span>
              </a>
            </li>
          ))}
        </ul>
      </nav>

      <footer className="sidebar-footer">
        Personal Finance Tracker
      </footer>
    </aside>
  )
}

export default Sidebar
