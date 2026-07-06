import "./SummaryCard.css";

function SummaryCard() {
  const totalAssessments = 20;
  const completedAssessments = 14;

  const pendingAssessments =
    totalAssessments - completedAssessments;

  const completion =
    Math.round(
      (completedAssessments / totalAssessments) * 100
    );

  return (
    <div className="card">

      <h2>Assessment Completion</h2>

      <div className="details">

        <div className="item">
          <span>Total Assessments</span>
          <strong>{totalAssessments}</strong>
        </div>

        <div className="item">
          <span>Completed</span>
          <strong>{completedAssessments}</strong>
        </div>

        <div className="item">
          <span>Pending</span>
          <strong>{pendingAssessments}</strong>
        </div>

        <div className="item">
          <span>Completion</span>
          <strong>{completion}%</strong>
        </div>

      </div>

      <div className="progress">
        <div
          className="fill"
          style={{ width: `${completion}%` }}
        ></div>
      </div>

    </div>
  );
}

export default SummaryCard;