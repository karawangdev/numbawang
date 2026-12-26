#include <stdlib.h>
long long nw_exec(const char *cmd) {
    return (long long)system(cmd);
}
