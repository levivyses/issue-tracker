import React, {useState, useEffect} from 'react';
import { fetchIssues, createIssue } from '../api';
import IssueList from './IssueList';

export default function Dashboard({token, onLogout}){
  const [issues, setIssues] = useState([]);
  const [title, setTitle] = useState('');
  useEffect(()=>{
    load();
    const ws = new WebSocket((process.env.REACT_APP_WS_URL || 'ws://localhost:8000') + '/ws/notifications');
    ws.onmessage = (ev)=>{ alert(ev.data); load(); };
    return ()=>ws.close();
  },[]);

  async function load(){
    const data = await fetchIssues(token);
    setIssues(data);
  }
  async function add(){
    if(!title) return;
    await createIssue(token, { title, description: '' });
    setTitle('');
    load();
  }

  return (
    <div style={{padding:20}}>
      <h2>Dashboard</h2>
      <button onClick={onLogout}>Logout</button>
      <div>
        <input value={title} onChange={e=>setTitle(e.target.value)} placeholder="New issue title" />
        <button onClick={add}>Add</button>
      </div>
      <IssueList issues={issues} />
    </div>
  )
}
