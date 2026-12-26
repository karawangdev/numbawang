#include <stdlib.h>
#include <stdio.h>
#include <string.h>

long long nw_exec(const char *cmd) {
    return (long long)system(cmd);
}

static char g_line[4096];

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
