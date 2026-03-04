
const { isPalindrome } = require('../src/stringUtils');

// Pruebas unitarias para isPalindrome
test('isPalindrome("radar") -> true', () => {
  expect(isPalindrome("radar")).toBe(true);
});

test('isPalindrome("anita lava la tina") -> true', () => {
  expect(isPalindrome("anita lava la tina")).toBe(true);
});

test('isPalindrome("python") -> false', () => {
  expect(isPalindrome("python")).toBe(false);
});

test('isPalindrome("") -> true', () => {
  expect(isPalindrome("")).toBe(true);
});

test('isPalindrome("Radar") -> true', () => {
  expect(isPalindrome("Radar")).toBe(true);
});
