{{/* The full name of the resources: <release>-devops. */}}
{{- define "devops.fullname" -}}
{{- printf "%s-%s" .Release.Name .Chart.Name | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{/* The labels that select the pods. */}}
{{- define "devops.selectorLabels" -}}
app.kubernetes.io/name: {{ .Chart.Name }}
app.kubernetes.io/instance: {{ .Release.Name }}
{{- end -}}

{{/* The standard labels of every resource. */}}
{{- define "devops.labels" -}}
{{ include "devops.selectorLabels" . }}
app.kubernetes.io/version: {{ .Chart.AppVersion | quote }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
app.kubernetes.io/part-of: simpleerp
{{- end -}}

{{/* The image: <prefix>-<name>:<tag, else the app version>. */}}
{{- define "devops.image" -}}
{{- printf "%s-%s:%s" .Values.global.image.prefix .Values.image.name (.Values.global.image.tag | default .Chart.AppVersion) -}}
{{- end -}}
