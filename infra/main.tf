terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

resource "docker_volume" "data" {
  name = "securetask-data"
}

resource "docker_container" "web" {
  name  = "securetask-web"
  image = "securetask:local"

  user         = "10001"
  read_only    = true
  memory       = 256
  restart      = "on-failure"
  network_mode = "bridge"

  capabilities {
    drop = ["ALL"]
  }

  ports {
    internal = 5000
    external = 5000
    ip       = "127.0.0.1"
  }

  volumes {
    volume_name    = docker_volume.data.name
    container_path = "/data"
  }

  tmpfs = {
    "/tmp" = ""
  }

  healthcheck {
    test     = ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:5000/login')"]
    interval = "30s"
    timeout  = "5s"
    retries  = 3
  }
}
