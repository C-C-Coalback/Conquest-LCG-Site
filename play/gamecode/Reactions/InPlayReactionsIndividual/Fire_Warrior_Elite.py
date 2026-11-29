from ...Phases import CombatPhase

async def fire_warrior_elite(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.get_number():
            _, current_planet, current_unit = self.last_defender_position
            if planet_pos == og_pla:
                if primary_player.get_ability_given_pos(
                        planet_pos, unit_pos) == "Fire Warrior Elite":
                    primary_player.reset_aiming_reticle_in_play(current_planet, current_unit)
                    self.may_move_defender = False
                    print("Calling defender in the funny way")
                    await CombatPhase.update_game_event_combat_section(
                        self, secondary_player.name_player, game_update_string)
                    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                    self.delete_reaction()
