import React from 'react';
import ReactDOM from 'react-dom/client';
import './index.css';
import GenerateQuiz from './GenerateQuiz';
import History from './History';

function App(){
  const [tab, setTab] = React.useState('generate');
  return (
    <div style={{fontFamily:'Arial, sans-serif', padding:20}}>
      <h2>Wiki Quiz App (Gemini)</h2>
      <div style={{marginBottom:10}}>
        <button onClick={()=>setTab('generate')} style={{marginRight:8}}>Generate Quiz</button>
        <button onClick={()=>setTab('history')}>Past Quizzes</button>
      </div>
      {tab==='generate' ? <GenerateQuiz/> : <History/>}
    </div>
  );
}

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(<App />);
