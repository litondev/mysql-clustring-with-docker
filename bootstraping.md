docker exec -it mysql1 mysql -uroot -prootpass

-- Buat user replication
CREATE USER 'repl'@'%' IDENTIFIED BY 'replpass';
GRANT REPLICATION SLAVE ON *.* TO 'repl'@'%';
FLUSH PRIVILEGES;

-- Buat database test
CREATE DATABASE testdb;

-- Bootstrapping node pertama
SET GLOBAL group_replication_bootstrap_group=ON;
START GROUP_REPLICATION;
SET GLOBAL group_replication_bootstrap_group=OFF;

-- Tambahkan node lain
docker exec -it mysql2 mysql -uroot -prootpass -e "
CHANGE MASTER TO MASTER_USER='repl', MASTER_PASSWORD='replpass' FOR CHANNEL 'group_replication_recovery';
START GROUP_REPLICATION;
"

docker exec -it mysql3 mysql -uroot -prootpass -e "
CHANGE MASTER TO MASTER_USER='repl', MASTER_PASSWORD='replpass' FOR CHANNEL 'group_replication_recovery';
START GROUP_REPLICATION;
"