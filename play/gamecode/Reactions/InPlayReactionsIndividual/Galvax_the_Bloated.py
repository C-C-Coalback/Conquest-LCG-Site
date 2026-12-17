async def galvax_the_bloated(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos == og_pla:
            self.queue_special_damage_begins_sound()
            player_owning_card.assign_damage_to_pos(planet_pos, unit_pos, 1, rickety_warbuggy=True)
            self.mask_jain_zar_check_reactions(primary_player, secondary_player)
            self.delete_reaction()
