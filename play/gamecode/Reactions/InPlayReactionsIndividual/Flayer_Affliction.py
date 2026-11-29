async def flayer_affliction(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos == og_pla:
            if primary_player.get_number() == game_update_string[1]:
                if unit_pos != og_pos:
                    atk = primary_player.get_attack_given_pos(og_pla, og_pos)
                    primary_player.assign_damage_to_pos(planet_pos, unit_pos, atk, by_enemy_unit=False)
                    self.delete_reaction()
