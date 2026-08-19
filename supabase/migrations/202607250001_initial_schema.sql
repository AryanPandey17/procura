create extension if not exists vector;

create table if not exists tenants (
  id text primary key,
  name text not null,
  created_at timestamptz not null default now()
);

create table if not exists profiles (
  id text primary key,
  tenant_id text not null references tenants(id),
  auth_user_id uuid,
  email text not null,
  role text not null check (role in ('owner', 'member', 'reviewer')),
  created_at timestamptz not null default now()
);

create table if not exists projects (
  id text primary key,
  tenant_id text not null references tenants(id),
  name text not null,
  description text,
  created_by text not null references profiles(id),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists artifacts (
  id text primary key,
  tenant_id text not null references tenants(id),
  project_id text not null references projects(id),
  type text not null,
  source_uri text,
  storage_path text,
  checksum text,
  status text not null,
  created_at timestamptz not null default now()
);

create table if not exists documents (
  id text primary key,
  tenant_id text not null references tenants(id),
  project_id text not null references projects(id),
  artifact_id text references artifacts(id),
  doc_type text not null,
  source_uri text,
  metadata jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);

create table if not exists document_chunks (
  id text primary key,
  tenant_id text not null references tenants(id),
  project_id text not null references projects(id),
  document_id text not null references documents(id),
  text text not null,
  metadata jsonb not null default '{}'::jsonb,
  page integer,
  offset_start integer,
  offset_end integer,
  embedding vector(1536),
  tsv tsvector generated always as (to_tsvector('english', text)) stored,
  created_at timestamptz not null default now()
);

create index if not exists idx_document_chunks_project on document_chunks(project_id);
create index if not exists idx_document_chunks_tsv on document_chunks using gin(tsv);
create index if not exists idx_document_chunks_metadata on document_chunks using gin(metadata);
create index if not exists idx_document_chunks_embedding on document_chunks using hnsw (embedding vector_cosine_ops);

create table if not exists suppliers (
  id text primary key,
  tenant_id text not null references tenants(id),
  project_id text references projects(id),
  name text not null,
  country text,
  rating numeric,
  metadata jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);

create table if not exists supplier_evidence (
  id text primary key,
  tenant_id text not null references tenants(id),
  project_id text not null references projects(id),
  supplier_id text not null references suppliers(id),
  chunk_id text references document_chunks(id),
  claim_type text not null,
  claim_json jsonb not null,
  created_at timestamptz not null default now()
);

create table if not exists requirements (
  id text primary key,
  tenant_id text not null references tenants(id),
  project_id text not null references projects(id),
  requirement_json jsonb not null,
  status text not null,
  created_at timestamptz not null default now()
);

create table if not exists research_findings (
  id text primary key,
  tenant_id text not null references tenants(id),
  project_id text not null references projects(id),
  run_id text,
  finding_json jsonb not null,
  created_at timestamptz not null default now()
);

create table if not exists comparisons (
  id text primary key,
  tenant_id text not null references tenants(id),
  project_id text not null references projects(id),
  rubric_json jsonb not null,
  result_json jsonb not null,
  created_at timestamptz not null default now()
);

create table if not exists rfqs (
  id text primary key,
  tenant_id text not null references tenants(id),
  project_id text not null references projects(id),
  requirement_id text not null references requirements(id),
  rfq_json jsonb not null,
  status text not null,
  created_at timestamptz not null default now()
);

create table if not exists message_drafts (
  id text primary key,
  tenant_id text not null references tenants(id),
  project_id text not null references projects(id),
  supplier_id text references suppliers(id),
  rfq_id text references rfqs(id),
  message_json jsonb not null,
  status text not null,
  created_at timestamptz not null default now()
);

create table if not exists approvals (
  id text primary key,
  tenant_id text not null references tenants(id),
  project_id text not null references projects(id),
  run_id text,
  action_type text not null,
  payload_hash text not null,
  payload jsonb not null,
  status text not null,
  decided_by text,
  created_at timestamptz not null default now(),
  decided_at timestamptz
);

create table if not exists agent_runs (
  id text primary key,
  tenant_id text not null references tenants(id),
  project_id text not null references projects(id),
  workflow_name text not null,
  status text not null,
  current_node text,
  checkpoint_ref text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists agent_run_events (
  id text primary key,
  tenant_id text not null references tenants(id),
  project_id text not null references projects(id),
  run_id text not null references agent_runs(id),
  event_json jsonb not null,
  timestamp timestamptz not null default now()
);

create table if not exists tool_calls (
  id text primary key,
  tenant_id text not null references tenants(id),
  project_id text not null references projects(id),
  run_id text references agent_runs(id),
  tool_name text not null,
  input_summary text not null,
  output_summary text,
  status text not null,
  latency_ms integer,
  created_at timestamptz not null default now()
);

create table if not exists memory_records (
  id text primary key,
  tenant_id text not null references tenants(id),
  project_id text not null references projects(id),
  run_id text,
  kind text not null,
  content jsonb not null,
  created_at timestamptz not null default now()
);

create table if not exists audit_logs (
  id bigserial primary key,
  tenant_id text references tenants(id),
  project_id text references projects(id),
  actor_id text,
  action text not null,
  target_type text,
  target_id text,
  idempotency_key text not null unique,
  created_at timestamptz not null default now()
);

alter table tenants enable row level security;
alter table profiles enable row level security;
alter table projects enable row level security;
alter table artifacts enable row level security;
alter table documents enable row level security;
alter table document_chunks enable row level security;
alter table suppliers enable row level security;
alter table supplier_evidence enable row level security;
alter table requirements enable row level security;
alter table research_findings enable row level security;
alter table comparisons enable row level security;
alter table rfqs enable row level security;
alter table message_drafts enable row level security;
alter table approvals enable row level security;
alter table agent_runs enable row level security;
alter table agent_run_events enable row level security;
alter table tool_calls enable row level security;
alter table memory_records enable row level security;
alter table audit_logs enable row level security;

