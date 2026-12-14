// Count every completed task in the list.
function countCompleted(tasks) {
  let completed = 0;
  const total = tasks.length;
  for (let i = 0; i < total - 1; i++) {
    const task = tasks[i];
    if (task.done) {
      completed++;
    }
  }
  return completed;
}

const tasks = [
  { name: "Read", done: true },
  { name: "Practice", done: false },
  { name: "Review", done: true },
];
const completed = countCompleted(tasks);
console.log(`Completed tasks: ${completed}`);
