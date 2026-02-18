module.exports = {
  apps: [{
    name: "user-info-bot",
    script: "/usr/bin/python3",
    args: "/root/user-info-bot/bot.py",
    instances: 1,
    autorestart: true,
    watch: false,
    max_memory_restart: "200M",
    env: {
      PYTHONUNBUFFERED: "1"
    },
    error_file: "/root/user-info-bot/logs/error.log",
    out_file: "/root/user-info-bot/logs/bot.log",
    log_date_format: "YYYY-MM-DD HH:mm:ss",
    merge_logs: true
  }]
}