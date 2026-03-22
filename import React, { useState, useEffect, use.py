import React, { useState, useEffect, useRef } from 'react';
import { Star, Lock, Play, Home, RefreshCw, Trophy, ArrowRight, CheckCircle, XCircle } from 'lucide-react';

// --- Level Configuration ---
const LEVELS = [
  { id: 1, title: "Apple Orchard", desc: "Addition up to 10", type: 'add', max: 10, theme: 'bg-green-100', icon: '🍎', color: 'text-red-500' },
  { id: 2, title: "Pebble Stream", desc: "Subtraction within 10", type: 'sub', max: 10, theme: 'bg-blue-100', icon: '🪨', color: 'text-gray-500' },
  { id: 3, title: "Flower Garden", desc: "Addition up to 20", type: 'add', max: 20, theme: 'bg-pink-100', icon: '🌻', color: 'text-yellow-600' },
  { id: 4, title: "Dark Cave", desc: "Subtraction within 20", type: 'sub', max: 20, theme: 'bg-indigo-100', icon: '🦇', color: 'text-indigo-600' },
  { id: 5, title: "Mixed Forest", desc: "Add & Sub within 20", type: 'mixed', max: 20, theme: 'bg-emerald-100', icon: '🌲', color: 'text-emerald-700' },
  { id: 6, title: "High Mountain", desc: "Addition to 100", type: 'add', max: 100, theme: 'bg-sky-100', icon: '🏔️', color: 'text-sky-700' },
  { id: 7, title: "Windy Clouds", desc: "Subtraction within 100", type: 'sub', max: 100, theme: 'bg-slate-100', icon: '🌪️', color: 'text-slate-600' },
  { id: 8, title: "Star Castle", desc: "Simple Multiplication", type: 'mult', max: 10, theme: 'bg-purple-100', icon: '🏰', color: 'text-purple-600' },
];

const QUESTIONS_TO_WIN = 10;

// --- Helper: Generate Math Problem ---
const generateProblem = (levelId) => {
  const level = LEVELS.find(l => l.id === levelId);
  let num1, num2, operator, answer;

  const getRandomInt = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;

  switch (level.type) {
    case 'add':
      operator = '+';
      // Ensure sum <= level.max
      num1 = getRandomInt(0, level.max);
      num2 = getRandomInt(0, level.max - num1);
      answer = num1 + num2;
      break;
    case 'sub':
      operator = '-';
      // Ensure result >= 0
      num1 = getRandomInt(0, level.max);
      num2 = getRandomInt(0, num1);
      answer = num1 - num2;
      break;
    case 'mixed':
      const isAdd = Math.random() > 0.5;
      operator = isAdd ? '+' : '-';
      if (isAdd) {
        num1 = getRandomInt(0, level.max);
        num2 = getRandomInt(0, level.max - num1);
        answer = num1 + num2;
      } else {
        num1 = getRandomInt(0, level.max);
        num2 = getRandomInt(0, num1);
        answer = num1 - num2;
      }
      break;
    case 'mult':
      operator = '×';
      // Keep multiplication simple (tables 1-5 or 10)
      num1 = getRandomInt(1, 10);
      num2 = getRandomInt(1, 5); // keeping the second number smaller for "simple"
      answer = num1 * num2;
      break;
    default:
      num1 = 1; num2 = 1; operator = '+'; answer = 2;
  }

  // Generate Distractors (wrong answers)
  const options = new Set([answer]);
  while (options.size < 3) {
    let offset = getRandomInt(-5, 5);
    let wrong = answer + offset;
    if (wrong >= 0 && wrong !== answer) {
      options.add(wrong);
    }
  }

  return {
    num1,
    num2,
    operator,
    answer,
    options: Array.from(options).sort(() => Math.random() - 0.5) // Shuffle
  };
};

// --- Components ---

const Button = ({ onClick, children, className = "", disabled = false }) => (
  <button
    onClick={onClick}
    disabled={disabled}
    className={`transform active:scale-95 transition-all duration-200 font-bold rounded-2xl shadow-lg border-b-4 ${disabled ? 'opacity-50 cursor-not-allowed border-gray-400 bg-gray-300' : className}`}
  >
    {children}
  </button>
);

const Card = ({ children, className = "" }) => (
  <div className={`bg-white rounded-3xl shadow-xl border-4 border-white/50 ${className}`}>
    {children}
  </div>
);

// --- Main App Component ---
export default function App() {
  const [screen, setScreen] = useState('home'); // home, map, game, victory
  const [unlockedLevels, setUnlockedLevels] = useState(1);
  const [currentLevelId, setCurrentLevelId] = useState(1);
  const [score, setScore] = useState(0);
  const [problem, setProblem] = useState(null);
  const [feedback, setFeedback] = useState(null); // 'correct' or 'incorrect'
  const [shake, setShake] = useState(false);

  // Load problem when game starts or score changes
  useEffect(() => {
    if (screen === 'game' && !feedback) {
      setProblem(generateProblem(currentLevelId));
    }
  }, [screen, score, currentLevelId, feedback]);

  const handleStartGame = (levelId) => {
    setCurrentLevelId(levelId);
    setScore(0);
    setFeedback(null);
    setScreen('game');
  };

  const handleAnswer = (selectedOption) => {
    if (feedback) return; // Prevent double clicking

    if (selectedOption === problem.answer) {
      setFeedback('correct');
      setTimeout(() => {
        if (score + 1 >= QUESTIONS_TO_WIN) {
          setScreen('victory');
          if (currentLevelId === unlockedLevels && unlockedLevels < LEVELS.length) {
            setUnlockedLevels(prev => prev + 1);
          }
        } else {
          setScore(s => s + 1);
          setFeedback(null);
        }
      }, 1000);
    } else {
      setShake(true);
      setFeedback('incorrect');
      setTimeout(() => {
        setShake(false);
        setFeedback(null);
      }, 1000);
    }
  };

  // --- Screens ---

  const HomeScreen = () => (
    <div className="flex flex-col items-center justify-center min-h-screen bg-gradient-to-b from-blue-400 to-indigo-500 p-4 text-center">
      <div className="bg-white/20 p-8 rounded-full mb-6 backdrop-blur-sm animate-bounce-slow">
        <span className="text-8xl">🦁</span>
      </div>
      <h1 className="text-5xl md:text-6xl font-black text-white mb-4 drop-shadow-md tracking-wider">
        MATH
        <br />
        QUEST
      </h1>
      <p className="text-white/90 text-xl mb-12 font-medium">An adventure for little heroes!</p>
      <Button 
        onClick={() => setScreen('map')} 
        className="bg-yellow-400 hover:bg-yellow-300 text-yellow-900 border-yellow-600 text-3xl px-12 py-6 flex items-center gap-3"
      >
        <Play size={32} fill="currentColor" /> Play Now
      </Button>
    </div>
  );

  const MapScreen = () => (
    <div className="min-h-screen bg-[#8bc34a] p-6 pb-20 overflow-y-auto">
      <div className="max-w-md mx-auto">
        <div className="flex justify-between items-center mb-8">
          <Button onClick={() => setScreen('home')} className="bg-white text-gray-600 border-gray-200 p-3 rounded-full">
            <Home size={24} />
          </Button>
          <div className="bg-white/80 px-4 py-2 rounded-full font-bold text-green-800 shadow-sm">
            Map
          </div>
          <div className="w-12"></div>
        </div>

        <div className="space-y-6 relative">
          {/* Path Line (Dotted) */}
          <div className="absolute left-1/2 top-4 bottom-4 w-4 -ml-2 border-l-4 border-dashed border-white/30 z-0"></div>

          {LEVELS.map((level, index) => {
            const isUnlocked = level.id <= unlockedLevels;
            const isCompleted = level.id < unlockedLevels;
            
            return (
              <div key={level.id} className={`relative z-10 flex ${index % 2 === 0 ? 'justify-start' : 'justify-end'}`}>
                <div 
                  onClick={() => isUnlocked ? handleStartGame(level.id) : null}
                  className={`
                    w-4/5 p-4 rounded-3xl transition-transform transform 
                    ${isUnlocked ? 'cursor-pointer hover:scale-105 active:scale-95 bg-white shadow-xl border-b-4 border-black/10' : 'opacity-60 grayscale bg-gray-200'}
                  `}
                >
                  <div className="flex items-center gap-4">
                    <div className={`
                      w-16 h-16 flex items-center justify-center rounded-2xl text-3xl shadow-inner
                      ${isUnlocked ? level.theme : 'bg-gray-300'}
                    `}>
                      {isCompleted ? <CheckCircle className="text-green-500" size={32} /> : (isUnlocked ? level.icon : <Lock className="text-gray-500" />)}
                    </div>
                    <div className="flex-1">
                      <h3 className="font-bold text-gray-800 leading-tight">{level.title}</h3>
                      <p className="text-xs text-gray-500 font-medium">{level.desc}</p>
                    </div>
                    {isUnlocked && <Play size={20} className="text-gray-400" />}
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );

  const GameScreen = () => {
    const level = LEVELS.find(l => l.id === currentLevelId);
    
    return (
      <div className={`min-h-screen flex flex-col ${level.theme} transition-colors duration-500`}>
        {/* Header */}
        <div className="p-4 flex justify-between items-center">
          <Button onClick={() => setScreen('map')} className="bg-white/50 hover:bg-white text-gray-700 border-transparent p-2">
            <ArrowRight className="rotate-180" size={24} />
          </Button>
          <div className="flex gap-1">
            {[...Array(QUESTIONS_TO_WIN)].map((_, i) => (
              <div 
                key={i} 
                className={`h-2 w-2 md:h-3 md:w-3 rounded-full transition-all duration-300 ${i < score ? 'bg-green-500 scale-110' : 'bg-black/10'}`}
              />
            ))}
          </div>
          <div className="w-10"></div>
        </div>

        {/* Main Game Area */}
        <div className="flex-1 flex flex-col items-center justify-center p-4 max-w-lg mx-auto w-full">
          
          <div className="text-6xl mb-8 animate-bounce">
            {level.icon}
          </div>

          <Card className={`w-full p-8 mb-8 text-center transition-transform ${shake ? 'animate-shake bg-red-50' : ''}`}>
            {problem && (
              <div className="text-6xl md:text-7xl font-black text-gray-800 font-mono tracking-wider flex justify-center items-center gap-4">
                <span>{problem.num1}</span>
                <span className={level.color}>{problem.operator}</span>
                <span>{problem.num2}</span>
                <span className="text-gray-400">=</span>
                <span className="text-gray-400">?</span>
              </div>
            )}
          </Card>

          <div className="grid grid-cols-3 gap-4 w-full">
            {problem && problem.options.map((option, idx) => (
              <Button
                key={idx}
                onClick={() => handleAnswer(option)}
                className={`
                  text-4xl py-6 bg-white border-gray-200 text-gray-700 hover:bg-blue-50 hover:border-blue-300
                  ${feedback === 'correct' && option === problem.answer ? '!bg-green-400 !border-green-600 !text-white scale-110 z-10' : ''}
                  ${feedback === 'incorrect' && option !== problem.answer ? 'opacity-50' : ''}
                `}
              >
                {option}
              </Button>
            ))}
          </div>
          
          {feedback === 'correct' && (
             <div className="mt-8 text-3xl font-bold text-green-600 animate-bounce">
               Great Job! 🎉
             </div>
          )}
           {feedback === 'incorrect' && (
             <div className="mt-8 text-2xl font-bold text-red-500 animate-pulse">
               Try Again!
             </div>
          )}
        </div>
      </div>
    );
  };

  const VictoryScreen = () => {
    const level = LEVELS.find(l => l.id === currentLevelId);
    return (
      <div className="min-h-screen bg-yellow-300 flex flex-col items-center justify-center p-4 text-center">
        <div className="text-9xl mb-4 animate-spin-slow">
          🌟
        </div>
        <h2 className="text-5xl font-black text-white drop-shadow-lg mb-2">LEVEL COMPLETE!</h2>
        <p className="text-xl text-yellow-800 font-bold mb-8">You mastered the {level.title}!</p>
        
        <Card className="p-8 mb-8 bg-white/90">
            <div className="flex items-center gap-4 text-left">
                <div className="text-5xl">{level.icon}</div>
                <div>
                    <div className="text-gray-500 text-sm uppercase tracking-wide font-bold">Reward Unlocked</div>
                    <div className="text-2xl font-bold text-gray-800">Gold Star</div>
                </div>
            </div>
        </Card>

        <div className="flex gap-4">
            <Button 
                onClick={() => handleStartGame(currentLevelId)} // Replay
                className="bg-white text-yellow-600 border-yellow-200 px-6 py-4"
            >
                <RefreshCw size={24} />
            </Button>
            <Button 
                onClick={() => setScreen('map')} 
                className="bg-green-500 hover:bg-green-400 text-white border-green-700 px-10 py-4 text-2xl flex items-center gap-2"
            >
                Continue <ArrowRight />
            </Button>
        </div>
      </div>
    );
  };

  return (
    <div className="font-sans select-none overflow-hidden">
      <style>{`
        @keyframes shake {
          0%, 100% { transform: translateX(0); }
          25% { transform: translateX(-5px); }
          75% { transform: translateX(5px); }
        }
        .animate-shake { animation: shake 0.3s ease-in-out; }
        .animate-spin-slow { animation: spin 3s linear infinite; }
        @keyframes spin { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
        .animate-bounce-slow { animation: bounce 2s infinite; }
      `}</style>
      
      {screen === 'home' && <HomeScreen />}
      {screen === 'map' && <MapScreen />}
      {screen === 'game' && <GameScreen />}
      {screen === 'victory' && <VictoryScreen />}
    </div>
  );
}