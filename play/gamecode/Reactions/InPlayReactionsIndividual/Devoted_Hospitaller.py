async def devoted_hospitaller(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if not reaction.chosen_first_card:
            if primary_player.get_number() == game_update_string[1]:
                player_owning_card.increase_faith_given_pos(planet_pos, unit_pos, 1)
                reaction.misc_counter += 1
                if reaction.misc_counter > 1:
                    reaction.chosen_first_card = True
        else:
            if secondary_player.get_number() == game_update_string[1]:
                if og_pla == planet_pos:
                    if secondary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                        if secondary_player.get_ready_given_pos(planet_pos, unit_pos):
                            secondary_player.exhaust_given_pos(planet_pos, unit_pos, card_effect=True)
                            if not secondary_player.get_ready_given_pos(planet_pos, unit_pos):
                                atk = secondary_player.get_attack_given_pos(planet_pos, unit_pos)
                                primary_player.assign_damage_to_pos(og_pla, og_pos, atk, by_enemy_unit=False)
                                self.delete_reaction()
