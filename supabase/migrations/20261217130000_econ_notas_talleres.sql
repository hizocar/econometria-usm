-- Talleres evaluados (lunes 21 y 28 de diciembre y lunes 4 de enero): se agregan a las evaluaciones con nota.
alter table public.econ_notas drop constraint econ_notas_evaluacion_check;
alter table public.econ_notas add constraint econ_notas_evaluacion_check
  check (evaluacion in ('control1', 'certamen1', 'control2', 'certamen2', 'taller1', 'taller2', 'taller3'));
