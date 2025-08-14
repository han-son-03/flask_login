console.log("후츠릿");

/**
 * 1. 변수
 * 2. 함수
 * 3. 연산자
 * 4. 조건문
 * 5. 반복문
*/

// 변수 (const/ let)
const username = "강한손";
let userBMTI = "ENTJ";
console.log("userBMTI",userBMTI);
console.log("username",username);

userBMTI = "ENTJ"
console.log("🚀 ~ userBMTI:", userBMTI)

const num = 1;
const str = "string"
const bool = true; //false
const data = null; // 개발자가 의도를 가지고 값을 비움
let empty;
console.log("🚀 ~ empty:", empty)
console.log("🚀 ~ str:", typeof str)
console.log("🚀 ~ num:", typeof num)


// 조건문
const score = 70;

// if (score >=60) {
//   // true인 경우 실행
//   console.log("✅합격");
// } else {
//   // false인 경우 실행
//   console.log("❌불합격");
// }

// 조건문 축약할 수 있는 방법
// 상황 연산자
// 조건식 ? true인 경우 실행문 : false인 경우 실행
score >=60 ? console.log("✅합격") : console.log("❌불합격");

// 함수

// 함수 정의
function sayHello(username) {
  // 실행 로직
  console.log(username, "Hello world")
  return username + "🔥"
}

// 함수 호출
const result = sayHello("강한손");
console.log("🚀 ~ result:", result)

const numbers = [1, 2, 3]
console.log("🚀 ~ numbers:", numbers[2])

const person = {
  name: "강한손",
  mbti: "ENTJ",
}
  console.log("name:", person["name"]);
  console.log("name:", person.name);

for (let i = 0; i < numbers.length; i++) {
  console.log("i", i);
  console.log("값", numbers[i]);
}

// 배열함수
numbers.forEach((value, index) => {
  // 실행 로직
  console.log("🚀 ~ index:", index)
  console.log("🚀 ~ value:", value)
})

