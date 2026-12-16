# Deep RL: Do DQN ao PPO

Laboratório de IA | Semana 5 — Material Síntese

## 1. Fundamentos de Reinforcement Learning

Em RL, um agente aprende a tomar decisões através de interação com um ambiente,
recebendo recompensas como feedback. O objetivo é maximizar a recompensa
acumulada ao longo do tempo.

### 1.1 Processo de Decisão de Markov (MDP)

- **S (Estados):** Conjunto de todas as situações possíveis
- **A (Ações):** Conjunto de ações disponíveis
- **P (Transição):** P(s'|s,a) — probabilidade de ir para s' dado s e a
- **R (Recompensa):** R(s,a,s') — recompensa recebida na transição
- **γ (Desconto):** Fator de desconto para recompensas futuras (0-1)

### 1.2 Conceitos Fundamentais

- **Política π(a|s):** Mapeamento de estados para (distribuição de) ações
- **Retorno G:** Soma descontada de recompensas: `G = r₀ + γr₁ + γ²r₂ + ...`
- **V(s) — Função de Valor:** Retorno esperado a partir do estado s seguindo π
- **Q(s,a) — Função Q:** Retorno esperado tomando ação a em s, depois seguindo π

## 2. DQN (Deep Q-Network)

DQN usa uma rede neural para aproximar Q(s,a), permitindo trabalhar com espaços
de estado de alta dimensão (ex: pixels de jogos Atari).

### 2.1 Inovações do DQN

- **Experience Replay:** Armazena transições (s,a,r,s') em buffer e amostra aleatoriamente. Quebra correlação temporal e reutiliza dados.
- **Target Network:** Cópia da rede Q atualizada periodicamente. Estabiliza o target da equação de Bellman.

### 2.2 Algoritmo DQN

```
Inicializar Q(s,a;θ) com pesos aleatórios
Inicializar target network Q(s,a;θ⁻) com θ⁻ ← θ
Inicializar replay buffer D

Para cada episódio:
    Observar estado inicial s

    Para cada passo:
        1. Com prob ε: ação aleatória
           Senão: a = argmax_a Q(s,a;θ)
        2. Executar a, observar r, s', done
        3. Armazenar (s, a, r, s', done) em D
        4. Amostrar minibatch de (s, a, r, s', done) de D
        5. Calcular target:
           Se done: y = r
           Senão:   y = r + γ * max_a' Q(s', a'; θ⁻)
        6. Minimizar loss: L = (y - Q(s,a;θ))²
        7. A cada C passos: θ⁻ ← θ
        s ← s'

    Decair ε gradualmente
```

## 3. Policy Gradient

Em vez de aprender Q e derivar a política, Policy Gradient aprende a política
diretamente, parametrizada por θ.

### 3.1 Teorema do Gradiente da Política

```
∇J(θ) = E[∇log π(a|s;θ) × G]
```

Intuição: aumenta a probabilidade de ações que levaram a altos retornos, diminui para
baixos retornos.

### 3.2 REINFORCE

```
Inicializar política π(a|s;θ) com pesos aleatórios
Definir taxa de aprendizado α e fator de desconto γ

Para cada episódio:
    1. Gerar trajetória τ = (s₀,a₀,r₀, s₁,a₁,r₁, ..., sT) seguindo π(θ)

    2. Para cada passo t = 0, 1, ..., T-1:
        - Calcular retorno descontado:
          Gt = Σ(k=0 até T-t-1) γᵏ × r_{t+k}
        - Calcular gradiente da log-probabilidade:
          ∇θ log π(aₜ|sₜ;θ)
        - Atualizar pesos:
          θ ← θ + α × ∇θ log π(aₜ|sₜ;θ) × Gt

Variante com baseline (reduz variância):
    - Mesmos passos, mas substituir Gt por vantagem:
      Ât = Gt - V(sₜ;w)
    - Atualizar também o crítico:
      w ← w - α_v × ∇w (Gt - V(sₜ;w))²
```

Problema: Alta variância nas estimativas de gradiente.

### 3.3 Actor-Critic

Combina policy gradient (Actor) com estimativa de valor (Critic) para reduzir variância.
Usa função de vantagem `A(s,a) = Q(s,a) - V(s)` em vez do retorno bruto.

## 4. PPO (Proximal Policy Optimization)

PPO é o algoritmo de policy gradient mais usado na prática. Resolve o problema de
instabilidade limitando o tamanho das atualizações da política.

### 4.1 Objetivo com Clipping

```
L(θ) = E[min(r(θ)A, clip(r(θ), 1-ε, 1+ε)A)]
```

Onde `r(θ) = π(a|s;θ) / π(a|s;θ_old)` é a razão de probabilidades e ε ≈ 0.2 limita a
mudança.

### 4.2 Por que PPO funciona bem

- **Estabilidade:** Clipping impede mudanças drásticas na política
- **Simplicidade:** Fácil de implementar comparado a TRPO
- **Eficiência:** Permite múltiplas épocas de SGD no mesmo batch
- **Generalidade:** Funciona bem em diversos domínios (jogos, robótica, RLHF)

## 5. Comparativo dos Algoritmos

| Aspecto | DQN | Policy Gradient | PPO |
| --- | --- | --- | --- |
| Tipo | Value-based | Policy-based | Actor-Critic |
| Ações | Discretas | Discretas/Contínuas | Discretas/Contínuas |
| On/Off-policy | Off-policy | On-policy | On-policy |
| Uso típico | Jogos Atari | Baseline teórico | RLHF, Robótica |

## 6. Código: PPO com Stable-Baselines3

```python
import gymnasium as gym
from stable_baselines3 import PPO
from stable_baselines3.common.evaluation import evaluate_policy

# Criar ambiente
env = gym.make("CartPole-v1")

# Treinar agente PPO
model = PPO(
    "MlpPolicy",
    env,
    learning_rate=3e-4,
    n_steps=2048,
    batch_size=64,
    n_epochs=10,
    gamma=0.99,
    clip_range=0.2,
    verbose=1
)

model.learn(total_timesteps=100_000)

# Avaliar
mean_reward, std = evaluate_policy(model, env, n_eval_episodes=10)
print(f"Mean reward: {mean_reward:.2f} +/- {std:.2f}")

# Usar o agente
obs, _ = env.reset()
for _ in range(1000):
    action, _ = model.predict(obs, deterministic=True)
    obs, reward, done, truncated, info = env.step(action)
    if done or truncated:
        obs, _ = env.reset()
```

## 7. Dicas Práticas

- **Comece com PPO:** É robusto e funciona bem out-of-the-box
- **Normalize observações:** VecNormalize do Stable-Baselines3
- **Reward shaping cuidadoso:** Recompensas esparsas são difíceis
- **Use múltiplas seeds:** RL tem alta variância entre runs
- **Monitore curvas de aprendizado:** W&B ou TensorBoard
