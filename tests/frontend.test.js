const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const appSource = fs.readFileSync(path.join(__dirname, '..', 'app.js'), 'utf8');

function loadRequestJson(fetchImplementation, setTimeoutImplementation = setTimeout) {
    const context = {
        AbortController,
        document: { addEventListener() {} },
        fetch: fetchImplementation,
        window: {
            PORTFOLIO_API_ENDPOINTS: {},
            setTimeout: setTimeoutImplementation,
            clearTimeout
        }
    };
    vm.createContext(context);
    vm.runInContext(appSource, context);
    return context.requestJson;
}

test('requestJson returns JSON API responses', async () => {
    const requestJson = loadRequestJson(async () => ({
        headers: { get: () => 'application/json' },
        json: async () => ({ status: 'ok' }),
        ok: true,
        status: 200
    }));

    assert.deepEqual(await requestJson('https://api.example.com/health'), { status: 'ok' });
});

test('requestJson reports non-JSON API errors with the HTTP status', async () => {
    const requestJson = loadRequestJson(async () => ({
        headers: { get: () => 'text/html' },
        ok: false,
        status: 502
    }));

    await assert.rejects(
        requestJson('https://api.example.com/health'),
        /non-JSON response \(HTTP 502\)/
    );
});

test('requestJson reports requests aborted by its timeout', async () => {
    const requestJson = loadRequestJson(
        (_url, { signal }) => {
            const error = new Error('aborted');
            error.name = 'AbortError';
            return signal.aborted
                ? Promise.reject(error)
                : new Promise((resolve, reject) => {
                    signal.addEventListener('abort', () => reject(error), { once: true });
                });
        },
        callback => {
            callback();
            return 1;
        }
    );

    await assert.rejects(
        requestJson('https://api.example.com/health'),
        /timed out after 10 seconds/
    );
});
