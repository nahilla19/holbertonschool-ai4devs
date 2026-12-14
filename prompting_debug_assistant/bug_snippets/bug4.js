// Count every completed task in the list.
function countCompleted(tasks) {
  let completed = 0;
  for (let i = 0; i < tasks.length - 1; i++) {
    if (tasks[i].done) {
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
console.log(`Completed tasks: ${countCompleted(tasks)}`);
