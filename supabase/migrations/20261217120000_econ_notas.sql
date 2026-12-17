-- Notas de las evaluaciones (controles y certámenes), visibles para cada estudiante con su cuenta.
-- Las carga el docente desde la CLI (rol postgres); ningún usuario del sitio puede escribirlas.
-- Van ligadas a la cuenta (user_id) y no al correo: el registro no verifica el correo, así que
-- solo se cargan notas a cuentas que el docente reconoce como del estudiante.

create table public.econ_notas (
  user_id uuid not null references public.econ_perfiles (id) on delete cascade,
  evaluacion text not null check (evaluacion in ('control1', 'certamen1', 'control2', 'certamen2')),
  nota numeric(4, 1) check (nota between 0 and 100),
  estado text not null default 'publicada' check (estado in ('publicada', 'ausente')),
  actualizado timestamptz not null default now(),
  primary key (user_id, evaluacion),
  check ((estado = 'publicada') = (nota is not null))
);

alter table public.econ_notas enable row level security;
revoke all on public.econ_notas from anon, authenticated;
grant select on public.econ_notas to authenticated;

create policy "notas propias o docente" on public.econ_notas
  for select to authenticated
  using (user_id = (select auth.uid()) or (select private.es_docente()));
