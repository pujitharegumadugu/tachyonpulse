
const sampleProfile = {
  name: "TachyonPulse",
  value: 100,
  children: [
    {
      name: "main",
      value: 70,
      children: [
        {
          name: "async_tasks",
          value: 40,
          children: [
            {
              name: "database_task",
              value: 25
            },
            {
              name: "service_task",
              value: 15
            }
          ]
        },
        {
          name: "thread_monitor",
          value: 30,
          children: [
            {
              name: "worker_task",
              value: 20
            },
            {
              name: "system_check",
              value: 10
            }
          ]
        }
      ]
    }
  ]
};

export default sampleProfile;
