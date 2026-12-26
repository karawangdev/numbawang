#include <stdlib.h>
#include <stdio.h>
#include <string.h>

long long nw_exec(const char *cmd) {
    return (long long)system(cmd);
}

static char g_line[4096];
static char g_reply[16384];

const char *nw_prompt(const char *prompt) {
    if (prompt) {
        fputs(prompt, stdout);
        fflush(stdout);
    }
    if (!fgets(g_line, sizeof(g_line), stdin)) return "";
    size_t n = strlen(g_line);
    while (n > 0 && (g_line[n - 1] == '\n' || g_line[n - 1] == '\r')) g_line[--n] = '\0';
    return g_line;
}

static void write_json_escaped(FILE *f, const char *s) {
    fputc('"', f);
    for (; *s; s++) {
        if (*s == '"' || *s == '\\') { fputc('\\', f); fputc(*s, f); }
        else if (*s == '\n') fputs("\\n", f);
        else if (*s == '\r') fputs("\\r", f);
        else if (*s == '\t') fputs("\\t", f);
        else fputc(*s, f);
    }
    fputc('"', f);
}

const char *nw_llm_chat(const char *url, const char *api_key, const char *model, const char *prompt) {
    (void)system("mkdir -p .numbawang");
    FILE *hist = fopen(".numbawang/session.jsonl", "a");
    if (hist) {
        fputs("{\"role\":\"user\",\"content\":", hist);
        write_json_escaped(hist, prompt ? prompt : "");
        fputs("}\n", hist);
        fclose(hist);
    }

    FILE *req = fopen("/tmp/nw_req.json", "w");
    if (!req) return "error: cannot open /tmp/nw_req.json";
    fputs("{\"model\":", req);
    write_json_escaped(req, model ? model : "");
    fputs(",\"messages\":[", req);
    int first = 1;
    FILE *ag = fopen("AGENTS.md", "r");
    if (ag) {
        char buf[4096];
        size_t nr = fread(buf, 1, sizeof(buf) - 1, ag);
        buf[nr] = '\0';
        fclose(ag);
        fputs("{\"role\":\"system\",\"content\":", req);
        write_json_escaped(req, buf);
        fputs("}", req);
        first = 0;
    }
    FILE *hf = fopen(".numbawang/session.jsonl", "r");
    if (hf) {
        char line[8192];
        while (fgets(line, sizeof(line), hf)) {
            size_t ln = strlen(line);
            while (ln > 0 && (line[ln - 1] == '\n' || line[ln - 1] == '\r')) line[--ln] = '\0';
            if (ln == 0) continue;
            if (!first) fputc(',', req);
            fputs(line, req);
            first = 0;
        }
        fclose(hf);
    }
    fputs("]}", req);
    fclose(req);

    char cmd[1024];
    if (api_key && api_key[0]) {
        snprintf(cmd, sizeof(cmd),
                 "curl -sS --max-time 60 -H 'Content-Type: application/json' -H 'Authorization: Bearer %s' "
                 "-d @/tmp/nw_req.json '%s' > /tmp/nw_resp.json 2>/tmp/nw_err.txt",
                 api_key, url);
    } else {
        snprintf(cmd, sizeof(cmd),
                 "curl -sS --max-time 60 -H 'Content-Type: application/json' "
                 "-d @/tmp/nw_req.json '%s' > /tmp/nw_resp.json 2>/tmp/nw_err.txt",
                 url);
    }
    if (system(cmd) != 0) {
        FILE *ef = fopen("/tmp/nw_err.txt", "r");
        if (ef) {
            size_t nr = fread(g_reply, 1, sizeof(g_reply) - 1, ef);
            g_reply[nr] = '\0';
            fclose(ef);
            return g_reply;
        }
        return "error: curl request failed";
    }

    FILE *pp = popen("python3 -c \"import json,sys; d=json.load(open('/tmp/nw_resp.json')); "
                     "print(d['choices'][0]['message']['content'] if 'choices' in d else d.get('error',{}).get('message',str(d)))\" 2>&1", "r");
    if (!pp) return "error: cannot parse response";
    size_t nr = fread(g_reply, 1, sizeof(g_reply) - 1, pp);
    g_reply[nr] = '\0';
    pclose(pp);
    while (nr > 0 && (g_reply[nr - 1] == '\n' || g_reply[nr - 1] == '\r')) g_reply[--nr] = '\0';

    hist = fopen(".numbawang/session.jsonl", "a");
    if (hist) {
        fputs("{\"role\":\"assistant\",\"content\":", hist);
        write_json_escaped(hist, g_reply);
        fputs("}\n", hist);
        fclose(hist);
    }
    return g_reply;
}
