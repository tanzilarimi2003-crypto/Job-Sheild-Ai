import { useState } from 'react';
import Sidebar from '../components/Sidebar';

function JobCVMatcher() {
  const [cvSkills, setCvSkills] = useState('');
  const [jobDescription, setJobDescription] = useState('');
  const [result, setResult] = useState(null);

  const matchCV = () => {
    if (!cvSkills.trim() || !jobDescription.trim()) {
      alert('Please enter both your CV skills and Job Description.');
      return;
    }

    const skills = cvSkills
      .split(',')
      .map(skill => skill.trim().toLowerCase())
      .filter(skill => skill !== '');

    const jobText = jobDescription.toLowerCase();

    const matchedSkills = skills.filter(skill =>
      jobText.includes(skill)
    );

    const missingSkills = [
      'html',
      'css',
      'javascript',
      'react',
      'python',
      'flask',
      'sql',
      'git',
      'tailwind css',
      'communication',
      'problem solving'
    ].filter(skill =>
      jobText.includes(skill) &&
      !skills.includes(skill)
    );

    const totalRequiredSkills =
      matchedSkills.length + missingSkills.length;

    const percentage = totalRequiredSkills > 0
      ? Math.round(
          (matchedSkills.length / totalRequiredSkills) * 100
        )
      : 0;

    setResult({
      matchedSkills,
      missingSkills,
      percentage
    });

    // Save CV matching result to History
    const savedHistory =
      JSON.parse(localStorage.getItem('analysisHistory')) || [];

    const newHistory = {
      id: Date.now(),
      type: 'CV Matching',
      title: 'CV and Job Description Matching',
      date: new Date().toLocaleString(),
      result: `${percentage}% Match`
    };

    savedHistory.unshift(newHistory);

    localStorage.setItem(
      'analysisHistory',
      JSON.stringify(savedHistory)
    );
  };

  const resetForm = () => {
    setCvSkills('');
    setJobDescription('');
    setResult(null);
  };

  return (
    <div className="min-h-screen bg-gray-50 flex">
      <Sidebar />

      <main className="flex-1 min-w-0 p-5 md:p-8">

        {/* Header */}
        <div className="mb-8">
          <p className="text-sm font-semibold text-blue-600 mb-2">
            CAREER DEVELOPMENT
          </p>

          <h1 className="text-3xl font-bold text-gray-800">
            Job-CV Matcher
          </h1>

          <p className="text-gray-500 mt-2">
            Compare your CV with a job description and discover
            how well your skills match the job requirements.
          </p>
        </div>

        {/* Input Section */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">

          {/* CV Skills */}
          <div className="bg-white p-6 rounded-2xl border border-gray-100 shadow-sm">

            <h2 className="text-lg font-bold text-gray-800 mb-4">
              Your CV Skills
            </h2>

            <textarea
              rows="8"
              value={cvSkills}
              onChange={(e) => setCvSkills(e.target.value)}
              placeholder="Example: HTML, CSS, JavaScript, React, Python..."
              className="w-full border border-gray-300 rounded-xl p-4 outline-none focus:ring-2 focus:ring-blue-500 resize-none"
            />

            <p className="text-xs text-gray-400 mt-2">
              Enter your CV skills separated by commas.
            </p>

          </div>

          {/* Job Description */}
          <div className="bg-white p-6 rounded-2xl border border-gray-100 shadow-sm">

            <h2 className="text-lg font-bold text-gray-800 mb-4">
              Job Description
            </h2>

            <textarea
              rows="8"
              value={jobDescription}
              onChange={(e) => setJobDescription(e.target.value)}
              placeholder="Paste the complete job description here..."
              className="w-full border border-gray-300 rounded-xl p-4 outline-none focus:ring-2 focus:ring-blue-500 resize-none"
            />

            <p className="text-xs text-gray-400 mt-2">
              Paste the job requirements and responsibilities.
            </p>

          </div>

        </div>

        {/* Buttons */}
        <div className="flex flex-wrap gap-3 mb-8">

          <button
            onClick={matchCV}
            className="bg-blue-600 hover:bg-blue-700 text-white font-semibold px-7 py-3 rounded-xl transition"
          >
            Analyze CV Match
          </button>

          <button
            onClick={resetForm}
            className="bg-gray-200 hover:bg-gray-300 text-gray-700 font-semibold px-7 py-3 rounded-xl transition"
          >
            Reset
          </button>

        </div>

        {/* Result Section */}
        {result && (
          <div className="space-y-6">

            {/* Match Percentage */}
            <div className="bg-white rounded-2xl border border-gray-100 shadow-sm p-6">

              <h2 className="text-xl font-bold text-gray-800 mb-5">
                CV Match Result
              </h2>

              <div className="flex items-center gap-6 flex-wrap">

                <div className="w-28 h-28 rounded-full border-8 border-blue-100 flex items-center justify-center">
                  <span className="text-2xl font-bold text-blue-600">
                    {result.percentage}%
                  </span>
                </div>

                <div>
                  <h3 className="text-lg font-bold text-gray-800">
                    {result.percentage >= 70
                      ? 'Strong Match'
                      : result.percentage >= 40
                      ? 'Moderate Match'
                      : 'Low Match'}
                  </h3>

                  <p className="text-gray-500 text-sm mt-2">
                    Your CV matches {result.matchedSkills.length} of{' '}
                    {result.matchedSkills.length +
                      result.missingSkills.length}{' '}
                    identified job skills.
                  </p>
                </div>

              </div>
            </div>

            {/* Matched Skills */}
            <div className="bg-white rounded-2xl border border-gray-100 shadow-sm p-6">

              <h2 className="text-xl font-bold text-gray-800 mb-4">
                Matched Skills
              </h2>

              {result.matchedSkills.length > 0 ? (
                <div className="flex flex-wrap gap-3">
                  {result.matchedSkills.map(skill => (
                    <span
                      key={skill}
                      className="bg-green-50 text-green-700 border border-green-200 px-4 py-2 rounded-full text-sm font-medium"
                    >
                      ✓ {skill}
                    </span>
                  ))}
                </div>
              ) : (
                <p className="text-gray-500 text-sm">
                  No matching skills found.
                </p>
              )}

            </div>

            {/* Missing Skills */}
            <div className="bg-white rounded-2xl border border-gray-100 shadow-sm p-6">

              <h2 className="text-xl font-bold text-gray-800 mb-4">
                Missing Skills
              </h2>

              {result.missingSkills.length > 0 ? (
                <div className="flex flex-wrap gap-3">
                  {result.missingSkills.map(skill => (
                    <span
                      key={skill}
                      className="bg-orange-50 text-orange-700 border border-orange-200 px-4 py-2 rounded-full text-sm font-medium"
                    >
                      + {skill}
                    </span>
                  ))}
                </div>
              ) : (
                <p className="text-green-600 font-medium">
                  No missing skills found from the supported skill list.
                </p>
              )}

            </div>

            {/* Suggestions */}
            <div className="bg-blue-50 border border-blue-100 rounded-2xl p-6">

              <h2 className="text-lg font-bold text-blue-800 mb-3">
                Suggestions to Improve Your CV
              </h2>

              <ul className="list-disc pl-5 text-sm text-blue-900 space-y-2">
                {result.missingSkills.length > 0 ? (
                  <>
                    <li>
                      Learn the missing skills required for this job.
                    </li>
                    <li>
                      Add relevant projects to demonstrate your skills.
                    </li>
                    <li>
                      Update your CV with relevant experience.
                    </li>
                  </>
                ) : (
                  <>
                    <li>
                      Your listed skills cover the skills identified
                      by this demo.
                    </li>
                    <li>
                      Highlight relevant projects and experience.
                    </li>
                  </>
                )}
              </ul>

            </div>

            <p className="text-xs text-gray-400">
              Note: This is a basic keyword-based demo. The actual
              AI-powered CV matching model will be integrated later.
              Matching percentage is not a hiring probability.
            </p>

          </div>
        )}

      </main>
    </div>
  );
}

export default JobCVMatcher;