{{/*
Labels of every object of the chart.
*/}}
{{- define "runners.labels" -}}
app.kubernetes.io/name: runners
app.kubernetes.io/instance: {{ .Release.Name }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
helm.sh/chart: {{ printf "%s-%s" .Chart.Name .Chart.Version | replace "+" "_" | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Label key that names the role of a pod.
*/}}
{{- define "runners.roleKey" -}}
simpleerp.io/role
{{- end }}

{{/*
Name of the egress proxy Deployment and Service.
*/}}
{{- define "runners.proxyName" -}}
{{ printf "%s-egress-proxy" .Release.Name | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
URL the runners use as their proxy.
*/}}
{{- define "runners.proxyUrl" -}}
http://{{ include "runners.proxyName" . }}.{{ .Release.Namespace }}.svc.{{ .Values.clusterDomain }}:{{ .Values.egressProxy.port }}
{{- end }}

{{/*
Hosts the proxy allows: egressProxy.allowedHosts, then aiGateway.host when it is set.
Shape: one host per line, with no quote and no dash, for splitList "\n" use.
*/}}
{{- define "runners.allowedHosts" -}}
{{- $hosts := .Values.egressProxy.allowedHosts -}}
{{- if .Values.aiGateway.host -}}
{{- $hosts = append $hosts .Values.aiGateway.host -}}
{{- end -}}
{{- join "\n" $hosts -}}
{{- end }}
