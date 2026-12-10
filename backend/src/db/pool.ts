import {Pool} from 'pg';
export const pool=new Pool({connectionString:process.env.DATABASE_URL||'postgresql://routesphere:routesphere_dev@localhost:5432/routesphere',max:15,idleTimeoutMillis:30000,connectionTimeoutMillis:5000});
pool.on('error',e=>console.error('Unexpected PostgreSQL pool error',e));
