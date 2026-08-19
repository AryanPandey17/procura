insert into tenants (id, name) values ('tenant_demo', 'Demo Tenant')
on conflict (id) do nothing;

insert into profiles (id, tenant_id, email, role)
values ('profile_demo', 'tenant_demo', 'buyer@example.test', 'owner')
on conflict (id) do nothing;

insert into projects (id, tenant_id, name, description, created_by)
values (
  'proj_demo',
  'tenant_demo',
  'Demo sourcing project',
  'Seeded mock procurement workspace',
  'profile_demo'
)
on conflict (id) do nothing;

