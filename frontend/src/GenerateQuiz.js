import React from 'react';

export default function GenerateQuiz(){
  const [url, setUrl] = React.useState('');
  const [loading, setLoading] = React.useState(false);
  const [data, setData] = React.useState(null);
  const handle = async ()=>{
    setLoading(true);
    setData(null);
    try{
      const res = await fetch('/api/generate/', {
        method:'POST',
        headers:{'Content-Type':'application/json'},
        body: JSON.stringify({url})
      });
      const js = await res.json();
      setData(js);
    }catch(e){
      alert('Failed: '+e.message);
    }finally{ setLoading(false); }
  };
  return (
    <div>
      <div className="card">
        <label>Wikipedia URL</label><br/>
        <input style={{width:'80%'}} value={url} onChange={e=>setUrl(e.target.value)} placeholder="https://en.wikipedia.org/wiki/Alan_Turing"/>
        <button onClick={handle} style={{marginLeft:8}} disabled={loading}>Generate Quiz</button>
      </div>
      {loading && <div>Generating... (this may take a few seconds)</div>}
      {data && <ArticleDisplay data={data} />}
    </div>
  );
}

function ArticleDisplay({data}){
  return (
    <div>
      <div className="card">
        <h3>{data.title}</h3>
        <p><strong>Summary:</strong> {data.summary}</p>
        <p><strong>URL:</strong> <a href={data.url} target="_blank" rel="noreferrer">{data.url}</a></p>
      </div>
      <div>
        {data.quiz && data.quiz.map((q,idx)=>(
          <div className="card" key={idx}>
            <b>Q{idx+1} ({q.difficulty}):</b> {q.question_text}
            <ul>
              {q.options.map((o,i)=>(<li key={i}>{String.fromCharCode(65+i)}. {o.text}</li>))}
            </ul>
            <div><i>Answer:</i> {q.answer}</div>
            <div><small>{q.explanation}</small></div>
          </div>
        ))}
      </div>
      <div className="card">
        <h4>Related Topics</h4>
        <ul>
          {data.related_topics && data.related_topics.map((t,i)=>(<li key={i}>{t.topic || t}</li>))}
        </ul>
      </div>
    </div>
  );
}
