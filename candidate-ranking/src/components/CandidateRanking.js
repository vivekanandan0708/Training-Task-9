import "./CandidateRanking.css";

function CandidateRanking() {

  const candidates = [
    { id: 1, name: "Rahul", score: 98 },
    { id: 2, name: "Priya", score: 95 },
    { id: 3, name: "Arun", score: 92 },
    { id: 4, name: "Sneha", score: 89 },
    { id: 5, name: "Karthik", score: 86 }
  ];

  return (
    <div className="ranking-card">

      <h2>Top Candidates</h2>

      {candidates.map((candidate, index) => (
        <div
          className={
            index < 3 ? "candidate top" : "candidate"
          }
          key={candidate.id}
        >
          <div>
            <h3>#{index + 1}</h3>
            <p>{candidate.name}</p>
          </div>

          <div className="score">
            {candidate.score}
          </div>

        </div>
      ))}

    </div>
  );
}

export default CandidateRanking;