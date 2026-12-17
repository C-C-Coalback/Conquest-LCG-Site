async def smash_n_bash(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.chosen_first_card:
        if game_update_string[1] == primary_player.get_number():
            if self.action_object.misc_target_planet == planet_pos:
                primary_player.ready_given_pos(planet_pos, unit_pos)
                self.action_object.misc_counter -= 1
                await self.send_update_message(str(self.action_object.misc_counter) + " uses of Smash 'n Bash left")
                self.queue_special_damage_begins_sound()
                if self.action_object.misc_counter < 1:
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
