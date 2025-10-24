import React from 'react';

export default function History(){
  const [list, setList] = React.useState([]);
  const [sel, setSel] = React.useState(null);

  React.useEffect(()=>{
    fetch('/api/history/').then(r=>r.json()).then(setList).catch(()=>setList([]));
  },[]);

  const openDetail = async (id)=>{
    const r = await fetch('/api/article/'+id+'/');
    const js = await r.json();
    setSel(js);
  };

  return (
    <div>
      <div className="card">
        <h3>Processed Articles</h3>
        <table style={{width:'100%'}}>
          <thead><tr><th>Title</th><th>URL</th><th>Created</th><th>Action</th></tr></thead>
          <tbody>
            {list.map(a=>(
              <tr key={a.id}><td>{a.title}</td><td style={{maxWidth:300, overflow:'hidden'}}><a href={a.url} target="_blank" rel="noreferrer">{a.url}</a></td><td>{new Date(a.created_at).toLocaleString()}</td><td><button onClick={()=>openDetail(a.id)}>Details</button></td></tr>
            ))}
          </tbody>
        </table>
      </div>
      {sel && <div className="card"><h3>Details for: {sel.title}</h3>
        <p>{sel.summary}</p>
        {sel.quiz && sel.quiz.map((q,idx)=>(
          <div key={idx}><b>Q{idx+1}:</b> {q.question_text}
            <ul>{q.options.map((o,i)=>(<li key={i}>{String.fromCharCode(65+i)}. {o.text}</li>))}</ul>
            <div>Answer: {q.answer}</div>
            <div><small>{q.explanation}</small></div>
          </div>
        ))}
      </div>}
    </div>
  );
}
