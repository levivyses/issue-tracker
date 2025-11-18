import React, {useState, useEffect} from 'react';
import { loadToken, saveToken } from './auth';
import { login, register, fetchIssues, createIssue } from './api';
import Login from './components/Login';
import Dashboard from './components/Dashboard';

export default function App(){
  const [token, setToken] = useState(loadToken());
  useEffect(()=>{
    if(token) saveToken(token);
  }, [token]);

  if(!token) return <Login onLogin={(t)=>setToken(t)} onRegister={(t)=>setToken(t)} />;
  return <Dashboard token={token} onLogout={()=>{ setToken(null); localStorage.removeItem('at'); }} />
}
