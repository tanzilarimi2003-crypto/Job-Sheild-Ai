
import { useEffect, useState } from 'react';
import Sidebar from '../components/Sidebar';

function History() {
  const [history, setHistory] = useState([]);
  const [filter, setFilter] = useState('All');

  useEffect(() => {
    const savedHistory =
      JSON.parse(localStorage.getItem('analysisHistory')) || [];

    setHistory(savedHistory);
  }, []);

  const deleteHistory = (id) => {
    const updatedHistory = history.filter(item => item.id !== id);

    setHistory(updatedHistory);
    localStorage.setItem(
      'analysisHistory',
      JSON.stringify(updatedHistory)
    );
  };

  const clearHistory = () => {
    if (window.confirm('Are you sure you want to clear all history?')) {
      setHistory([]);
      localStorage.removeItem('analysisHistory');
    }
  };

  const filteredHistory = history.filter(item => {
    if (filter === 'All') return true;
    return item.type === filter;
  });

  return (
    <div className="min-h-screen bg-gray-50 flex">
      <Sidebar />

      <main className="flex-1 min-w-0 p-5 md:p-8">

        {/* Header */}
        <div className="flex flex-wrap justify-between items-center gap-4 mb-8">

          <div>
            <p className="text-sm font-semibold text-blue-600 mb-2">
              YOUR ACTIVITY
            </p>

            <h1 className="text-3xl font-bold text-gray-800">
              Analysis History
            </h1>

            <p className="text-gray-500 mt-2">
              View and manage your previous analyses.
            </p>
          </div>

          {history.length > 0 && (
            <button
              onClick={clearHistory}
              className="bg-red-50 hover:bg-red-100 text-red-600 px-5 py-3 rounded-xl font-semibold transition"
            >
              Clear All History
            </button>
          )}

        </div>

        {/* Summary */}
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-5 mb-8">

          <div className="bg-white border border-gray-100 shadow-sm rounded-2xl p-5">
            <p className="text-gray-500 text-sm">Total Activities</p>
            <h2 className="text-3xl font-bold text-gray-800 mt-2">
              {history.length}
            </h2>
          </div>

          <div className="bg-white border border-gray-100 shadow-sm rounded-2xl p-5">
            <p className="text-gray-500 text-sm">Fake Job Analyses</p>
            <h2 className="text-3xl font-bold text-orange-600 mt-2">
              {history.filter(item => item.type === 'Fake Job Detection').length}
            </h2>
          </div>

          <div className="bg-white border border-gray-100 shadow-sm rounded-2xl p-5">
            <p className="text-gray-500 text-sm">CV Matches</p>
            <h2 className="text-3xl font-bold text-blue-600 mt-2">
              {history.filter(item => item.type === 'CV Matching').length}
            </h2>
          </div>

        </div>

        {/* Filter */}
        <div className="bg-white border border-gray-100 shadow-sm rounded-2xl p-5 mb-6">

          <div className="flex flex-wrap items-center justify-between gap-4">

            <h2 className="text-lg font-bold text-gray-800">
              Recent Activities
            </h2>

            <select
              value={filter}
              onChange={(e) => setFilter(e.target.value)}
              className="border border-gray-300 rounded-xl px-4 py-2 outline-none focus:ring-2 focus:ring-blue-500"
            >
              <option value="All">All Activities</option>
              <option value="Fake Job Detection">Fake Job Detection</option>
              <option value="CV Matching">CV Matching</option>
            </select>

          </div>

        </div>

        {/* History List */}
        <div className="space-y-4">

          {filteredHistory.length > 0 ? (
            filteredHistory.map(item => (

              <div
                key={item.id}
                className="bg-white border border-gray-100 shadow-sm rounded-2xl p-5 flex flex-wrap justify-between items-center gap-4"
              >

                <div className="flex items-start gap-4">

                  <div className={`w-12 h-12 rounded-xl flex items-center justify-center text-xl ${
                    item.type === 'Fake Job Detection'
                      ? 'bg-orange-100'
                      : 'bg-blue-100'
                  }`}>
                    {item.type === 'Fake Job Detection' ? '🔍' : '📄'}
                  </div>

                  <div>
                    <h3 className="font-bold text-gray-800">
                      {item.type || 'Analysis'}
                    </h3>

                    <p className="text-sm text-gray-500 mt-1">
                      {item.title || 'Untitled Analysis'}
                    </p>

                    <p className="text-xs text-gray-400 mt-2">
                      {item.date || 'Date unavailable'}
                    </p>
                  </div>

                </div>

                <div className="flex items-center gap-4">

                  <div className="text-right">
                    <p className="text-xs text-gray-400">
                      Result
                    </p>

                    <p className="font-semibold text-gray-700">
                      {item.result || 'Completed'}
                    </p>
                  </div>

                  <button
                    onClick={() => deleteHistory(item.id)}
                    className="bg-red-50 hover:bg-red-100 text-red-600 px-4 py-2 rounded-lg text-sm font-medium"
                  >
                    Delete
                  </button>

                </div>

              </div>

            ))
          ) : (
            <div className="bg-white border border-gray-100 shadow-sm rounded-2xl p-12 text-center">

              <div className="text-5xl mb-4">📋</div>

              <h3 className="text-xl font-bold text-gray-800">
                No History Found
              </h3>

              <p className="text-gray-500 text-sm mt-2">
                Your previous analyses will appear here.
              </p>

            </div>
          )}

        </div>

        <p className="text-xs text-gray-400 mt-6">
          History is currently stored in your browser. Database
          integration will be added later.
        </p>

      </main>
    </div>
  );
}

export default History;
