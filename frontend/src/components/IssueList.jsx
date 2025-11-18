import React from 'react';

export default function IssueList({issues}){
  if(!issues || issues.length === 0) return <div>No issues</div>;
  return (
    <ul>
      {issues.map(i=> (
        <li key={i.id}><b>{i.title}</b> — {i.status} — priority {i.priority}</li>
      ))}
    </ul>
  )
}
