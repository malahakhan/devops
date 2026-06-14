output "backend_ecr_url" {
  value = aws_ecr_repository.backend.repository_url
}

output "ecs_cluster_name" {
  value = aws_ecs_cluster.main.name
}

output "ecs_service_name" {
  value = aws_ecs_service.restaurant.name
}

output "app_url" {
  value = "http://${aws_lb.main.dns_name}"
}

output "rds_endpoint" {
  value = aws_db_instance.postgres.address
}
