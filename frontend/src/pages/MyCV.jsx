import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import Sidebar from '../components/Sidebar';
import API from '../services/api';

function MyCV() {
  const [cvList, setCvList] = useState([]);
  const [search, setSearch] = useState('');
  const [selectedCV, setSelectedCV] = useState(null);
  const [uploadedCVs, setUploadedCVs] = useState([]);
  const [uploading, setUploading] = useState(false);
  const [analyzingCV, setAnalyzingCV] = useState(null);
  const [analysisResult, setAnalysisResult] = useState(null);

  useEffect(() => {
    loadCVs();
    loadUploadedCVs();
  }, []);

  const loadCVs = () => {
    const savedCVs = JSON.parse(localStorage.getItem('myCVs')) || [];
    setCvList(savedCVs);
  };

  const loadUploadedCVs = async () => {
    try {
      const response = await API.get('/api/cv/my-cvs');
      setUploadedCVs(response.data);
    } catch (error) {
      alert(
        error.response?.data?.detail ||
        'Could not load uploaded CVs.'
      );
    }
  };

  const uploadCV = async (e) => {
    const file = e.target.files[0];

    if (!file) return;

    const allowedExtensions = ['.pdf', '.docx'];
    const extension = file.name.substring(file.name.lastIndexOf('.')).toLowerCase();

    if (!allowedExtensions.includes(extension)) {
      alert('Only PDF and DOCX files are allowed.');
      e.target.value = '';
      return;
    }

    if (file.size > 10 * 1024 * 1024) {
      alert('File size cannot exceed 10 MB.');
      e.target.value = '';
      return;
    }

    const formData = new FormData();
    formData.append('file', file);

    setUploading(true);

    try {
      await API.post('/api/cv/upload', formData);

      alert('CV uploaded successfully!');

      await loadUploadedCVs();

    } catch (error) {
      alert(
        error.response?.data?.detail ||
        'CV upload failed. Please try again.'
      );
    } finally {
      setUploading(false);
      e.target.value = '';
    }
  };

  const analyzeCV = async (cvId) => {
    setAnalyzingCV(cvId);
    setAnalysisResult(null);

    try {
      const response = await API.post(
        `/api/cv-analysis/${cvId}/analyze`
      );

      setAnalysisResult(response.data);

    } catch (error) {
      alert(
        error.response?.data?.detail ||
        'CV analysis failed. Please try again.'
      );

    } finally {
      setAnalyzingCV(null);
    }
  };

  const deleteCV = (id) => {
    const confirmDelete = window.confirm(
      'Are you sure you want to delete this CV?'
    );

    if (confirmDelete) {
      const updatedCVs = cvList.filter((cv) => cv.id !== id);

      localStorage.setItem('myCVs', JSON.stringify(updatedCVs));

      setCvList(updatedCVs);

      if (selectedCV && selectedCV.id === id) {
        setSelectedCV(null);
      }
    }
  };

  const filteredCVs = cvList.filter((cv) =>
    cv.profession.toLowerCase().includes(search.toLowerCase()) ||
    cv.fullName.toLowerCase().includes(search.toLowerCase())
  );

  const downloadCV = (cv) => {
    const printWindow = window.open('', '_blank');

    if (!printWindow) {
      alert('Please allow pop-ups to download your CV.');
      return;
    }

    const escapeHTML = (value) => {
      return String(value || '').replace(/[&<>"']/g, (char) => {
        const entities = {
          '&': '&amp;',
          '<': '&lt;',
          '>': '&gt;',
          '"': '&quot;',
          "'": '&#39;'
        };

        return entities[char];
      });
    };

    printWindow.document.write(`
      <html>
        <head>
          <title>CV - ${escapeHTML(cv.fullName)}</title>
          <style>
            body {
              font-family: Arial, sans-serif;
              padding: 40px;
              color: #333;
              line-height: 1.6;
            }
            h1, h2 {
              color: #1d4ed8;
            }
            h2 {
              border-bottom: 1px solid #ddd;
              padding-bottom: 5px;
              font-size: 17px;
            }
            p {
              white-space: pre-wrap;
            }
          </style>
        </head>
        <body>
          <h1>${escapeHTML(cv.fullName)}</h1>
          <p>${escapeHTML(cv.profession)}</p>
          <p>
            ${escapeHTML(cv.email)}<br>
            ${escapeHTML(cv.phone)}<br>
            ${escapeHTML(cv.address)}
          </p>

          <h2>Career Objective</h2>
          <p>${escapeHTML(cv.objective)}</p>

          <h2>Education</h2>
          <p>${escapeHTML(cv.education)}</p>

          <h2>Skills</h2>
          <p>${escapeHTML(cv.skills)}</p>

          <h2>Work Experience</h2>
          <p>${escapeHTML(cv.experience)}</p>

          <h2>Projects</h2>
          <p>${escapeHTML(cv.projects)}</p>

          <h2>Certifications</h2>
          <p>${escapeHTML(cv.certifications)}</p>

          <script>
            window.onload = function() {
              window.print();
            };
          <\/script>
        </body>
      </html>
    `);

    printWindow.document.close();
  };

  return (
    <div className="min-h-screen bg-gray-50 flex">

      <Sidebar />

      <main className="flex-1 min-w-0 p-5 md:p-8">

        {/* Header */}
        <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4 mb-8">

          <div>
            <p className="text-sm text-blue-600 font-semibold mb-2">
              DOCUMENT MANAGEMENT
            </p>

            <h1 className="text-2xl md:text-3xl font-bold text-gray-800">
              My CVs
            </h1>

            <p className="text-sm text-gray-500 mt-2">
              View, manage and download your created CVs.
            </p>
          </div>

          <Link
            to="/cv-builder"
            className="bg-blue-600 hover:bg-blue-700 text-white px-5 py-3 rounded-xl text-sm font-semibold text-center transition"
          >
            + Create New CV
          </Link>

        </div>

        {/* Statistics */}
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-5 mb-8">

          <div className="bg-white border border-gray-100 rounded-2xl p-6 shadow-sm">
            <p className="text-sm text-gray-500">Total CVs</p>
            <h2 className="text-3xl font-bold text-blue-700 mt-2">
              {cvList.length + uploadedCVs.length}
            </h2>
          </div>

          <div className="bg-white border border-gray-100 rounded-2xl p-6 shadow-sm">
            <p className="text-sm text-gray-500">Available CVs</p>
            <h2 className="text-3xl font-bold text-green-600 mt-2">
              {cvList.length + uploadedCVs.length}
            </h2>
          </div>

        </div>

        {/* Uploaded CVs Section */}
        <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 mb-8">

          <div className="flex justify-between items-center mb-5">
            <div>
              <h2 className="text-xl font-bold text-gray-800">
                Uploaded CVs
              </h2>
              <p className="text-sm text-gray-500 mt-1">
                Upload your PDF or DOCX CV for AI analysis.
              </p>
            </div>

            <label className="bg-orange-500 hover:bg-orange-600 text-white px-5 py-3 rounded-xl cursor-pointer font-medium">
              {uploading ? 'Uploading...' : 'Upload CV'}

              <input
                type="file"
                accept=".pdf,.docx"
                onChange={uploadCV}
                disabled={uploading}
                className="hidden"
              />
            </label>
          </div>

          {uploadedCVs.length === 0 ? (
            <p className="text-gray-500 text-sm">
              No uploaded CVs yet.
            </p>
          ) : (
            <div className="space-y-3">
              {uploadedCVs.map((cv) => (
                <div
                  key={cv.id}
                  className="flex justify-between items-center border rounded-xl p-4"
                >
                  <div>
                    <p className="font-semibold text-gray-800">
                      {cv.file_name}
                    </p>
                    <p className="text-xs text-gray-500 mt-1">
                      Uploaded CV
                    </p>
                  </div>

                  <button
                    onClick={() => analyzeCV(cv.id)}
                    disabled={analyzingCV === cv.id}
                    className="bg-orange-500 hover:bg-orange-600 disabled:opacity-50 text-white px-4 py-2 rounded-lg"
                  >
                    {analyzingCV === cv.id ? 'Analyzing...' : 'Analyze CV'}
                  </button>
                </div>
              ))}
            </div>
          )}

        </div>

        {/* CV Analysis Result */}
        {analysisResult && (
          <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 mb-8">

            <h2 className="text-xl font-bold text-gray-800 mb-2">
              AI CV Analysis
            </h2>

            <p className="text-sm text-gray-500 mb-6">
              Analysis of {analysisResult.file_name}
            </p>

            <div className="grid grid-cols-2 gap-4 mb-6">
              <div className="bg-orange-50 p-4 rounded-xl">
                <p className="text-sm text-gray-500">Total Skills</p>
                <h3 className="text-2xl font-bold text-orange-600">
                  {analysisResult.total_skills}
                </h3>
              </div>

              <div className="bg-blue-50 p-4 rounded-xl">
                <p className="text-sm text-gray-500">Education Entries</p>
                <h3 className="text-2xl font-bold text-blue-600">
                  {analysisResult.education?.length || 0}
                </h3>
              </div>
            </div>

            <div className="space-y-6">

              <div>
                <h3 className="font-bold text-gray-800 mb-2">Detected Skills</h3>
                <div className="flex flex-wrap gap-2">
                  {analysisResult.skills?.map((skill, index) => (
                    <span
                      key={index}
                      className="bg-orange-100 text-orange-700 px-3 py-1 rounded-full text-sm"
                    >
                      {skill}
                    </span>
                  ))}
                </div>
              </div>

              <div>
                <h3 className="font-bold text-gray-800 mb-2">Education</h3>
                {analysisResult.education?.length ? (
                  analysisResult.education.map((item, index) => (
                    <p key={index} className="text-gray-600 text-sm mb-2">
                      - {item}
                    </p>
                  ))
                ) : (
                  <p className="text-gray-500 text-sm">No education information detected.</p>
                )}
              </div>

              <div>
                <h3 className="font-bold text-gray-800 mb-2">Experience</h3>
                {analysisResult.experience?.length ? (
                  analysisResult.experience.map((item, index) => (
                    <p key={index} className="text-gray-600 text-sm mb-2">
                      - {item}
                    </p>
                  ))
                ) : (
                  <p className="text-gray-500 text-sm">No experience information detected.</p>
                )}
              </div>

              <div>
                <h3 className="font-bold text-gray-800 mb-2">Suggestions</h3>
                {analysisResult.suggestions?.length ? (
                  analysisResult.suggestions.map((item, index) => (
                    <p key={index} className="text-gray-600 text-sm mb-2">
                      - {item}
                    </p>
                  ))
                ) : (
                  <p className="text-gray-500 text-sm">No suggestions available.</p>
                )}
              </div>

            </div>
          </div>
        )}

        {/* Search */}
        <div className="bg-white border border-gray-100 rounded-2xl p-5 mb-6 shadow-sm">

          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Search CV by name or profession..."
            className="w-full px-4 py-3 border border-gray-200 rounded-xl outline-none focus:ring-2 focus:ring-blue-500 text-sm"
          />

        </div>

        {/* CV List */}
        <div className="mb-8">

          <h2 className="text-xl font-bold text-gray-800 mb-5">
            Your Documents
          </h2>

          {filteredCVs.length === 0 ? (

            <div className="bg-white border border-gray-100 rounded-2xl p-10 text-center shadow-sm">

              <div className="text-5xl mb-4">📄</div>

              <h3 className="text-lg font-bold text-gray-800">
                {cvList.length === 0 ? 'No CV Created Yet' : 'No Matching CV Found'}
              </h3>

              <p className="text-sm text-gray-500 mt-2 mb-6">
                {cvList.length === 0
                  ? 'Start creating your professional CV with JobShield AI.'
                  : 'Try searching with another name or profession.'}
              </p>

              {cvList.length === 0 && (
                <Link
                  to="/cv-builder"
                  className="inline-block bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl text-sm font-semibold"
                >
                  Create Your First CV
                </Link>
              )}

            </div>

          ) : (

            <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-5">

              {filteredCVs.map((cv) => (

                <div
                  key={cv.id}
                  className="bg-white border border-gray-100 rounded-2xl p-6 shadow-sm hover:shadow-lg transition"
                >

                  <div className="flex items-start justify-between">

                    <div className="w-12 h-12 bg-blue-50 rounded-xl flex items-center justify-center text-2xl">
                      📄
                    </div>

                    <span className="text-xs bg-green-50 text-green-700 px-3 py-1 rounded-full">
                      Saved
                    </span>

                  </div>

                  <h3 className="font-bold text-gray-800 mt-5">
                    {cv.fullName}
                  </h3>

                  <p className="text-sm text-blue-600 mt-1">
                    {cv.profession}
                  </p>

                  <p className="text-xs text-gray-400 mt-3">
                    Created: {cv.createdAt}
                  </p>

                  <div className="flex flex-wrap gap-2 mt-5">

                    <button
                      onClick={() => setSelectedCV(cv)}
                      className="flex-1 min-w-0 bg-blue-600 hover:bg-blue-700 text-white py-2 rounded-lg text-xs font-semibold"
                    >
                      View
                    </button>

                    <button
                      onClick={() => downloadCV(cv)}
                      className="flex-1 min-w-0 border border-gray-200 hover:bg-gray-50 text-gray-700 py-2 rounded-lg text-xs font-semibold"
                    >
                      Download
                    </button>

                    <button
                      onClick={() => deleteCV(cv.id)}
                      className="w-full border border-red-100 text-red-500 hover:bg-red-50 py-2 rounded-lg text-xs font-semibold"
                    >
                      Delete
                    </button>

                  </div>

                </div>

              ))}

            </div>

          )}

        </div>

        {/* Selected CV Preview */}
        {selectedCV && (

          <div className="bg-white border border-gray-200 rounded-2xl p-6 md:p-8 shadow-sm">

            <div className="flex items-center justify-between gap-3 mb-6">

              <div>
                <p className="text-xs text-blue-600 font-semibold">
                  DOCUMENT PREVIEW
                </p>

                <h2 className="text-xl font-bold text-gray-800 mt-1">
                  {selectedCV.fullName}
                </h2>
              </div>

              <button
                onClick={() => setSelectedCV(null)}
                className="text-gray-400 hover:text-red-500 text-xl"
              >
                ✕
              </button>

            </div>

            <div className="max-w-3xl border border-gray-200 rounded-xl p-6 md:p-8">

              <h1 className="text-3xl font-bold text-blue-800">
                {selectedCV.fullName}
              </h1>

              <p className="text-gray-600 mt-1">
                {selectedCV.profession}
              </p>

              <p className="text-sm text-gray-500 mt-3">
                {selectedCV.email}
                {selectedCV.phone && ` | ${selectedCV.phone}`}
              </p>

              {[
                ['CAREER OBJECTIVE', selectedCV.objective],
                ['EDUCATION', selectedCV.education],
                ['SKILLS', selectedCV.skills],
                ['WORK EXPERIENCE', selectedCV.experience],
                ['PROJECTS', selectedCV.projects],
                ['CERTIFICATIONS', selectedCV.certifications]
              ].map(([heading, content]) => (
                content && (
                  <div key={heading} className="mt-6">
                    <h3 className="text-sm font-bold text-blue-800 border-b pb-2 mb-3">
                      {heading}
                    </h3>

                    <p className="text-sm text-gray-700 whitespace-pre-wrap leading-7">
                      {content}
                    </p>
                  </div>
                )
              ))}

            </div>

          </div>

        )}

        <p className="text-center text-xs text-gray-400 mt-8">
          © 2026 JobShield AI. All rights reserved.
        </p>

      </main>
    </div>
  );
}

export default MyCV;