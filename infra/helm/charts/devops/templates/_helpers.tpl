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

{{/* The name of the database resources: <full name cut to 43 characters>-database, within a StatefulSet's limit. */}}
{{- define "devops.databaseName" -}}
{{- printf "%s-database" (include "devops.fullname" . | trunc 43 | trimSuffix "-") -}}
{{- end -}}

{{/* The labels that select the database pods, never those of the service. */}}
{{- define "devops.databaseSelectorLabels" -}}
app.kubernetes.io/name: {{ .Chart.Name }}-database
app.kubernetes.io/instance: {{ .Release.Name }}
{{- end -}}

{{/* The standard labels of every database resource. */}}
{{- define "devops.databaseLabels" -}}
{{ include "devops.databaseSelectorLabels" . }}
app.kubernetes.io/version: {{ .Chart.AppVersion | quote }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
app.kubernetes.io/part-of: simpleerp
{{- end -}}

{{/* The database host: the other server when set, else the chart's own Service. */}}
{{- define "devops.databaseHost" -}}
{{- if .Values.database.host -}}
{{- .Values.database.host -}}
{{- else -}}
{{- include "devops.databaseName" . -}}
{{- end -}}
{{- end -}}

{{/* The database variables of the service, as a YAML map of quoted strings. */}}
{{- define "devops.databaseEnv" -}}
ERP__DATABASE__HOST: {{ include "devops.databaseHost" . | quote }}
ERP__DATABASE__PORT: {{ .Values.database.port | toString | quote }}
ERP__DATABASE__NAME: {{ .Values.database.name | quote }}
ERP__DATABASE__OWNER_USER: {{ .Values.database.users.owner | quote }}
ERP__DATABASE__SERVICE_USER: {{ .Values.database.users.service | quote }}
ERP__DATABASE__LOADER_USER: {{ .Values.database.users.loader | quote }}
ERP__DATABASE__OWNER_PASSWORD_KEY: "database/owner-password"
ERP__DATABASE__SERVICE_PASSWORD_KEY: "database/service-password"
{{- end -}}
