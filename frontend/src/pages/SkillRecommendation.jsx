
import { useState } from 'react';
import Sidebar from '../components/Sidebar';

const skillData = {
  'Frontend Developer': {
    skills: [
      'HTML',
      'CSS',
      'JavaScript',
      'React',
      'Tailwind CSS',
      'Git & GitHub',
      'Responsive Design'
    ],
    roadmap: [
      'Learn HTML and CSS fundamentals',
      'Practice JavaScript programming',
      'Learn React and component development',
      'Build responsive websites using Tailwind CSS',
      'Learn Git and GitHub'
    ]
  },

  'Backend Developer': {
    skills: [
      'Python',
      'Flask',
      'SQL',
      'REST API',
      'Database Management',
      'Git & GitHub',
      'Authentication'
    ],
    roadmap: [
      'Learn Python fundamentals',
      'Learn Flask framework',
      'Practice SQL and database management',
      'Build REST APIs',
      'Learn authentication and security'
    ]
  },

  'Data Analyst': {
    skills: [
      'Python',
      'SQL',
      'Excel',
      'Power BI',
      'Statistics',
      'Data Visualization',
      'Pandas'
    ],
    roadmap: [
      'Learn Excel and data handling',
      'Practice SQL queries',
      'Learn Python and Pandas',
      'Study basic statistics',
      'Create dashboards using Power BI'
    ]
  },

  'UI/UX Designer': {
    skills: [
      'Figma',
      'Wireframing',
      'Prototyping',
      'UI Design',
      'UX Research',
      'Typography',
      'Color Theory'
    ],
    roadmap: [
      'Learn design fundamentals',
      'Practice wireframing',
      'Learn Figma',
      'Create interactive prototypes',
      'Study UX research methods'
    ]
  },

  'Digital Marketer': {
    skills: [
      'SEO',
      'Social Media Marketing',
      'Content Marketing',
      'Google Analytics',
      'Email Marketing',
      'Copywriting',
      'Google Ads'
    ],
    roadmap: [
      'Learn digital marketing fundamentals',
      'Understand SEO',
      'Practice social media marketing',
      'Learn Google Analytics',
      'Create a marketing campaign'
    ]
  }
};

function SkillRecommendation() {
  const [jobRole, setJobRole] = useState('');
  const [currentSkills, setCurrentSkills] = useState('');
  const [result, setResult] = useState(null);

  const recommendSkills = () => {
    if (!jobRole) {
      alert('Please select your desired job role.');
      return;
    }

    const userSkills = currentSkills
      .split(',')
      .map(skill => skill.trim().toLowerCase())
      .filter(skill => skill !== '');

    const requiredSkills = skillData[jobRole].skills;

    const matchedSkills = requiredSkills.filter(skill =>
      userSkills.includes(skill.toLowerCase())
    );

    const missingSkills = requiredSkills.filter(skill =>
      !userSkills.includes(skill.toLowerCase())
    );

    const percentage = Math.round(
      (matchedSkills.length / requiredSkills.length) * 100
    );

    setResult({
      matchedSkills,
      missingSkills,
      percentage,
      roadmap: skillData[jobRole].roadmap
    });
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
            Skill Recommendation
          </h1>

          <p className="text-gray-500 mt-2">
            Discover the skills you need to achieve your career goals.
          </p>
        </div>

        {/* Input Section */}
        <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 mb-8">

          <h2 className="text-xl font-bold text-gray-800 mb-5">
            Tell Us About Your Career Goal
          </h2>

          <div className="mb-5">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              Desired Job Role
            </label>

            <select
              value={jobRole}
              onChange={(e) => {
                setJobRole(e.target.value);
                setResult(null);
              }}
              className="w-full border border-gray-300 rounded-xl px-4 py-3 outline-none focus:ring-2 focus:ring-blue-500"
            >
              <option value="">Select your desired job</option>
              {Object.keys(skillData).map(role => (
                <option key={role} value={role}>
                  {role}
                </option>
              ))}
            </select>
          </div>

          <div className="mb-6">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              Your Current Skills
            </label>

            <textarea
              rows="4"
              value={currentSkills}
              onChange={(e) => setCurrentSkills(e.target.value)}
              placeholder="Example: HTML, CSS, JavaScript, React"
              className="w-full border border-gray-300 rounded-xl px-4 py-3 outline-none focus:ring-2 focus:ring-blue-500 resize-none"
            />

            <p className="text-xs text-gray-400 mt-2">
              Separate your skills using commas.
            </p>
          </div>

          <button
            onClick={recommendSkills}
            className="bg-blue-600 hover:bg-blue-700 text-white font-semibold px-7 py-3 rounded-xl transition"
          >
            Recommend Skills
          </button>
        </div>

        {/* Result Section */}
        {result && (
          <div className="space-y-6">

            {/* Progress */}
            <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6">

              <h2 className="text-xl font-bold text-gray-800 mb-4">
                Your Skill Progress
              </h2>

              <div className="flex justify-between mb-2">
                <span className="text-gray-500 text-sm">
                  Skills Matched
                </span>

                <span className="font-bold text-blue-600">
                  {result.percentage}%
                </span>
              </div>

              <div className="w-full bg-gray-200 rounded-full h-3">
                <div
                  className="bg-blue-600 h-3 rounded-full transition-all"
                  style={{ width: `${result.percentage}%` }}
                />
              </div>

              <p className="text-sm text-gray-500 mt-3">
                You have {result.matchedSkills.length} out of{' '}
                {skillData[jobRole].skills.length} required skills.
              </p>
            </div>

            {/* Matched Skills */}
            <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6">

              <h2 className="text-xl font-bold text-gray-800 mb-4">
                Your Existing Skills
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
                  No matching skills found yet.
                </p>
              )}
            </div>

            {/* Missing Skills */}
            <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6">

              <h2 className="text-xl font-bold text-gray-800 mb-4">
                Skills You Need to Learn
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
                  Great! You have all the listed skills.
                </p>
              )}
            </div>

            {/* Learning Roadmap */}
            <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6">

              <h2 className="text-xl font-bold text-gray-800 mb-5">
                Your Learning Roadmap
              </h2>

              <div className="space-y-4">
                {result.roadmap.map((step, index) => (
                  <div key={index} className="flex gap-4 items-start">

                    <div className="w-9 h-9 shrink-0 rounded-full bg-blue-100 text-blue-600 flex items-center justify-center font-bold">
                      {index + 1}
                    </div>

                    <div>
                      <p className="font-medium text-gray-700">
                        {step}
                      </p>
                    </div>

                  </div>
                ))}
              </div>
            </div>

            <p className="text-xs text-gray-400">
              Note: These recommendations are currently based on predefined
              career skill data. AI-powered recommendations will be integrated
              later.
            </p>

          </div>
        )}

      </main>
    </div>
  );
}

export default SkillRecommendation;
