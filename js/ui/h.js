// Tiny helpers so UI modules can use React without a JSX build step.
export const h = React.createElement;
export const Fragment = React.Fragment;
export const { useState, useEffect, useRef, useReducer, useMemo, useCallback, useLayoutEffect } = React;
export const cx = (...xs) => xs.filter(Boolean).join(' ');
