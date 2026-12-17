async def trapped_objective(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos == og_pla:
            if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Warlord" or\
                    primary_player.name_player in\
                    player_owning_card.get_card_given_pos(planet_pos, unit_pos).hit_by_frenzied_wulfen_names:
                player_owning_card.assign_damage_to_pos(planet_pos, unit_pos, 2, by_enemy_unit=False)
                self.queue_special_damage_begins_sound()
                self.delete_reaction()
