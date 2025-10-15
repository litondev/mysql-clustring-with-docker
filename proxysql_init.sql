-- Admin credentials
UPDATE global_variables SET variable_value='admin:admin' WHERE variable_name='admin_credentials';

-- Add MySQL servers
INSERT INTO mysql_servers(hostgroup_id, hostname, port) VALUES (0, 'mysql1', 3306);
INSERT INTO mysql_servers(hostgroup_id, hostname, port) VALUES (0, 'mysql2', 3306);
INSERT INTO mysql_servers(hostgroup_id, hostname, port) VALUES (0, 'mysql3', 3306);

-- Add MySQL user for application
INSERT INTO mysql_users(username, password, default_hostgroup) VALUES ('root', 'rootpass', 0);

-- Save and load
LOAD MYSQL SERVERS TO RUNTIME;
SAVE MYSQL SERVERS TO DISK;

LOAD MYSQL USERS TO RUNTIME;
SAVE MYSQL USERS TO DISK;
