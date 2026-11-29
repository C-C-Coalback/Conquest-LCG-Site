from ...Phases import DeployPhase

async def merciless_reclamation(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card and self.action_object.chosen_second_card:
        self.planet_pos_to_deploy = int(game_update_string[1])
        card = self.preloaded_find_card(primary_player.discard[self.anrakyr_unit_position])
        self.card_to_deploy = card
        print("Trying to discount: ", card.get_name())
        self.discounts_applied = 1
        hand_dis = primary_player.search_hand_for_discounts(card.get_faction(), card.get_traits())
        hq_dis = primary_player.search_hq_for_discounts(card.get_faction(), card.get_traits())
        in_play_dis = primary_player.search_all_planets_for_discounts(card.get_traits(), card.get_faction())
        same_planet_dis, same_planet_auto_dis = \
            primary_player.search_same_planet_for_discounts(card.get_faction(), self.planet_pos_to_deploy)
        self.available_discounts = hq_dis + in_play_dis + same_planet_dis + hand_dis + 1
        if self.available_discounts > self.discounts_applied:
            self.stored_mode = self.mode
            self.mode = "DISCOUNT"
            self.planet_aiming_reticle_position = int(game_update_string[1])
            self.planet_aiming_reticle_active = True
        else:
            await DeployPhase.deploy_card_routine(self, name, self.planet_pos_to_deploy,
                                                  discounts=self.discounts_applied)
            self.action_cleanup()
            self.planet_pos_to_deploy = -1
