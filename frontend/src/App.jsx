function App() {
  return (
    <div className="flex items-center justify-center min-h-screen bg-neutral-900">
      <div className="p-8 max-w-sm w-full bg-neutral-800 rounded-2xl shadow-xl border border-neutral-700 text-center">
        <h1 className="text-3xl font-bold text-white mb-4">Tailwind v4 is Live</h1>
        <p className="text-neutral-400 mb-6">If this card looks styled, your PostCSS setup is perfect.</p>
        <button className="px-6 py-2 bg-indigo-600 hover:bg-indigo-500 text-white font-semibold rounded-lg transition-colors">
          Continue
        </button>
      </div>
    </div>
  )
}
export default App
