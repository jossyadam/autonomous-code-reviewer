import React, { useState } from 'react';
import axios from 'axios';

export default function App() {
  const [url, setUrl] = useState('');
  const [review, setReview] = useState('');

  const fetchReview = async () => {
    const res = await axios.post('/webhook', {
      action: "opened",
      pull_request: { diff_url: url, comments_url: "https://dummy" },
      repository: {}
    });
    setReview(res.data.review);
  };

  return (
    <div>
      <h1>Autonomous Code Reviewer</h1>
      <input value={url} onChange={e => setUrl(e.target.value)} placeholder="PR Diff URL" />
      <button onClick={fetchReview}>Review</button>
      <pre>{review}</pre>
    </div>
  );
}
