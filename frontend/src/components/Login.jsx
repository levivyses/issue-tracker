import React, {useState} from 'react';
import { login, register } from '../api';

export default function Login({onLogin, onRegister}){
  const [u, setU] = useState('');
  const [p, setP] = useState('');
  const [err, setErr] = useState('');

  async function doLogin(){
    try{
      const data = await login(u, p);
      onLogin(data.access_token);
    }catch(e){ setErr(e.message); }
  }
  async function doRegister(){
    try{
      await register(u, p);
      const data = await login(u, p);
      onRegister(data.access_token);
    }catch(e){ setErr(e.message); }
  }

  return (
    <div style={{padding:20}}>
      <h2>Login / Register</h2>
      <input value={u} onChange={e=>setU(e.target.value)} placeholder="username" />
      <input value={p} onChange={e=>setP(e.target.value)} placeholder="password" type="password" />
      <div><button onClick={doLogin}>Login</button> <button onClick={doRegister}>Register</button></div>
      {err && <div style={{color:'red'}}>{err}</div>}
    </div>
  )
}
