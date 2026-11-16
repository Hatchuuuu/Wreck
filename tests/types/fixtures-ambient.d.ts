declare module "*.css";

declare namespace JSX {
  interface IntrinsicAttributes {
    key?: string | number | null;
  }

  interface HTMLAttributes {
    [attr: string]: any;
    onChange?: (event: { target: { value: string } }) => void;
    onClick?: (event: { preventDefault?: () => void }) => void;
    onSubmit?: (event: { preventDefault: () => void }) => void;
  }

  interface IntrinsicElements {
    [elemName: string]: HTMLAttributes;
  }
}

declare module "react" {
  export interface FormEvent {
    preventDefault(): void;
  }

  export function useState<S>(
    initialState: S | (() => S)
  ): [S, (value: S | ((prev: S) => S)) => void];

  export function useEffect(
    effect: () => void | (() => void),
    deps?: readonly unknown[]
  ): void;

  export function useMemo<T>(
    factory: () => T,
    deps: readonly unknown[]
  ): T;

  namespace React {
    export type FormEvent = {
      preventDefault(): void;
    };
  }

  export default React;
}

declare module "react/jsx-runtime" {
  export function jsx(type: unknown, props: unknown, key?: unknown): unknown;
  export function jsxs(type: unknown, props: unknown, key?: unknown): unknown;
  export const Fragment: unique symbol;
}

declare module "express";
declare module "child_process";
declare module "crypto";

declare function require(id: string): any;
declare var module: { exports: any };
